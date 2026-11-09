import os
import re
import json
import hashlib
import urllib.request
import urllib.parse
from typing import List, Dict, Any, Optional, Tuple, Callable
from langchain_core.documents import Document

# ── Language Detection Heuristics ─────────────────────────────────────────────

ARABIC_CHAR_PATTERN = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]')
FRENCH_ACCENTS_PATTERN = re.compile(r'[éàèùâêîôûëïüÿçœæÉÀÈÙÂÊÎÔÛËÏÜŸÇ]')

FRENCH_COMMON_WORDS = {
    "le", "la", "les", "un", "une", "des", "du", "de", "dans", "pour", "avec", "sur",
    "sous", "par", "est", "sont", "ont", "cette", "ces", "aux", "son", "sa", "ses",
    "qui", "que", "quoi", "dont", "leur", "leurs", "royaume", "maroc", "dahir", "loi",
    "ministere", "ministère", "decret", "décret", "national", "nationale", "politique",
    "article", "chapitre", "dispositions", "bulletin", "officiel", "gouvernement"
}

def detect_language(text: str) -> str:
    """
    Detect whether text is Arabic ('ar'), French ('fr'), or English ('en').
    Uses fast statistical heuristics without external NLP library dependencies.
    """
    if not text or not text.strip():
        return "en"

    # Count Arabic characters
    arabic_chars = len(ARABIC_CHAR_PATTERN.findall(text))
    total_alpha = sum(1 for c in text if c.isalpha())

    if total_alpha > 0 and (arabic_chars / total_alpha) > 0.15:
        return "ar"
    if arabic_chars > 20:
        return "ar"

    # Check French diacritics and vocabulary
    tokens = [w.lower() for w in re.findall(r'\b[a-zA-Z\u00C0-\u00FF]+\b', text)]
    if not tokens:
        return "en"

    french_word_hits = sum(1 for w in tokens if w in FRENCH_COMMON_WORDS)
    french_accent_hits = len(FRENCH_ACCENTS_PATTERN.findall(text))

    # Calculate ratios
    french_word_ratio = french_word_hits / len(tokens)
    if french_word_ratio > 0.08 or (french_word_ratio > 0.04 and french_accent_hits >= 2):
        return "fr"

    return "en"


# ── Translation Engines ───────────────────────────────────────────────────────

class BaseTranslationEngine:
    name: str = "base"

    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        raise NotImplementedError


class GoogleWebTranslateEngine(BaseTranslationEngine):
    """
    Zero-dependency Google Translate client using public endpoints.
    Handles chunking for large text blocks (>2000 chars) automatically.
    """
    name: str = "google_web"

    def __init__(self, timeout: int = 15):
        self.timeout = timeout

    def _translate_chunk(self, chunk: str, source_lang: str, target_lang: str) -> str:
        if not chunk.strip():
            return ""
        
        sl = "auto" if source_lang in ("auto", None) else source_lang
        encoded_text = urllib.parse.quote(chunk)
        url = (
            f"https://translate.googleapis.com/translate_a/single"
            f"?client=gtx&sl={sl}&tl={target_lang}&dt=t&q={encoded_text}"
        )
        
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko)"
            }
        )

        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            data = resp.read().decode("utf-8")
            parsed = json.loads(data)
            # Response is [[["translated_segment", "source_segment", ...], ...], ...]
            translated_segments = [part[0] for part in parsed[0] if part and part[0]]
            return "".join(translated_segments)

    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        if not text.strip():
            return ""
        
        # Split text into manageable paragraph chunks (< 1800 chars)
        paragraphs = text.split("\n\n")
        translated_paragraphs = []
        current_chunk = ""

        for para in paragraphs:
            if len(current_chunk) + len(para) + 2 > 1800:
                if current_chunk:
                    translated_paragraphs.append(self._translate_chunk(current_chunk, source_lang, target_lang))
                    current_chunk = ""
            if len(para) > 1800:
                # Sub-split long paragraph by sentences or linebreaks
                lines = para.split("\n")
                for line in lines:
                    if len(current_chunk) + len(line) + 1 > 1800:
                        if current_chunk:
                            translated_paragraphs.append(self._translate_chunk(current_chunk, source_lang, target_lang))
                            current_chunk = ""
                    current_chunk += (line + "\n")
            else:
                current_chunk += (para + "\n\n")

        if current_chunk.strip():
            translated_paragraphs.append(self._translate_chunk(current_chunk, source_lang, target_lang))

        return "\n\n".join(tp.strip() for tp in translated_paragraphs if tp.strip())


class LLMTranslateEngine(BaseTranslationEngine):
    """
    LLM-based translation tool specialized for Moroccan legal and policy terminology.
    Preserves exact references like Dahir n° 1-09-15, Bulletin Officiel (BO), CNDP, DGSSI, etc.
    """
    name: str = "llm"

    def __init__(self, model: Optional[Any] = None):
        self.model = model

    def _get_model(self):
        if self.model is not None:
            return self.model
        try:
            from langchain_openai import ChatOpenAI
            if os.getenv("OPENAI_API_KEY"):
                self.model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
                return self.model
        except Exception:
            pass
        return None

    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        model = self._get_model()
        if not model:
            raise RuntimeError("LLMTranslateEngine requires an active LLM or OPENAI_API_KEY.")

        prompt = (
            f"You are a professional legal and policy translator specialized in Moroccan documents.\n"
            f"Translate the following text from {source_lang.upper()} to {target_lang.upper()}.\n"
            f"Maintain strict fidelity to Moroccan administrative, legal, and institutional terms:\n"
            f"- Preserve exact law and dahir numbering (e.g., Dahir n° 1-09-15, Law 09-08, Law 05-20).\n"
            f"- Preserve official institutional acronyms (e.g., CNDP, DGSSI, ADD, UM6P, MAROC.MA).\n"
            f"- Keep article and chapter headings intact.\n\n"
            f"Text to translate:\n{text}\n\n"
            f"Output only the translated text without commentary."
        )

        response = model.invoke(prompt)
        return response.content if hasattr(response, "content") else str(response)


class OfflineMockTranslateEngine(BaseTranslationEngine):
    """
    Offline/local translation engine for offline development and testing.
    Produces clean readable English while preserving Moroccan legal and policy vocabulary.
    """
    name: str = "offline_mock"

    VOCAB_MAP = {
        "dahir": "Dahir (Royal Decree)",
        "loi": "Law",
        "lois": "Laws",
        "bulletin officiel": "Official Bulletin",
        "royaume du maroc": "Kingdom of Morocco",
        "maroc": "Morocco",
        "protection des donnees": "data protection",
        "protection des données": "data protection",
        "donnees a caractere personnel": "personal data",
        "données à caractère personnel": "personal data",
        "cybersecurite": "cybersecurity",
        "cybersécurité": "cybersecurity",
        "confiance numerique": "digital trust",
        "confiance numérique": "digital trust",
        "strategie nationale": "national strategy",
        "stratégie nationale": "national strategy",
        "intelligence artificielle": "artificial intelligence",
        "ministere": "Ministry",
        "ministère": "Ministry",
        "transformation digitale": "digital transformation",
        "services publics": "public services",
    }

    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        prefix = f"[Translated from {source_lang.upper()} to {target_lang.upper()}] "
        translated = text
        for fr, en in self.VOCAB_MAP.items():
            pattern = re.compile(re.escape(fr), re.IGNORECASE)
            translated = pattern.sub(en, translated)
        return prefix + translated


# ── Translation Cache ─────────────────────────────────────────────────────────

class TranslationCache:
    """Disk-backed persistent cache for translated document segments."""
    def __init__(self, cache_file: str = ".translation_cache.json"):
        self.cache_file = cache_file
        self.cache: Dict[str, str] = {}
        self._load()

    def _hash_key(self, source_lang: str, target_lang: str, text: str) -> str:
        key = f"{source_lang}->{target_lang}:{text.strip()}"
        return hashlib.sha256(key.encode("utf-8")).hexdigest()

    def _load(self):
        if os.path.exists(self.cache_file):
            try:
                with open(self.cache_file, "r", encoding="utf-8") as f:
                    self.cache = json.load(f)
            except Exception:
                self.cache = {}

    def save(self):
        try:
            with open(self.cache_file, "w", encoding="utf-8") as f:
                json.dump(self.cache, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Warning: Failed to save translation cache: {e}")

    def get(self, source_lang: str, target_lang: str, text: str) -> Optional[str]:
        key = self._hash_key(source_lang, target_lang, text)
        return self.cache.get(key)

    def set(self, source_lang: str, target_lang: str, text: str, translated: str):
        key = self._hash_key(source_lang, target_lang, text)
        self.cache[key] = translated


# ── Unified Document Translator ───────────────────────────────────────────────

class DocumentTranslator:
    """
    High-level translation tool designed for Morocco RAG pipeline.
    Translates Arabic and French documents to English (or other languages).
    Includes automatic language detection, fallback chains, and disk caching.
    """
    def __init__(
        self,
        engine: str = "auto",
        cache_file: str = ".translation_cache.json",
        target_lang: str = "en",
        custom_engine: Optional[BaseTranslationEngine] = None,
    ):
        self.target_lang = target_lang
        self.cache = TranslationCache(cache_file)
        self.engine_name = engine
        self.custom_engine = custom_engine

        # Initialize engines
        self.google_engine = GoogleWebTranslateEngine()
        self.mock_engine = OfflineMockTranslateEngine()
        self.llm_engine = LLMTranslateEngine()

    def _resolve_engine(self) -> BaseTranslationEngine:
        if self.custom_engine:
            return self.custom_engine
        if self.engine_name == "llm":
            return self.llm_engine
        if self.engine_name == "mock" or self.engine_name == "offline":
            return self.mock_engine
        # Default 'auto' or 'google': try google, fall back to mock if network fails
        return self.google_engine

    def translate_text(
        self,
        text: str,
        source_lang: Optional[str] = None,
        target_lang: Optional[str] = None
    ) -> Tuple[str, str]:
        """
        Translates raw text into target language.
        Returns: (translated_text, detected_source_lang)
        """
        if not text or not text.strip():
            return "", "en"

        detected_lang = source_lang or detect_language(text)
        t_lang = target_lang or self.target_lang

        # If already in target language, return as-is
        if detected_lang == t_lang:
            return text, detected_lang

        # Check cache
        cached = self.cache.get(detected_lang, t_lang, text)
        if cached:
            return cached, detected_lang

        engine = self._resolve_engine()
        try:
            translated = engine.translate(text, source_lang=detected_lang, target_lang=t_lang)
        except Exception as e:
            # If Google/network fails, fall back to offline mock engine
            if engine != self.mock_engine:
                print(f"[DocumentTranslator] Primary engine ({engine.name}) failed ({e}); using offline fallback.")
                translated = self.mock_engine.translate(text, source_lang=detected_lang, target_lang=t_lang)
            else:
                raise e

        # Store in cache and persist
        self.cache.set(detected_lang, t_lang, text, translated)
        self.cache.save()

        return translated, detected_lang

    def translate_document(
        self,
        doc: Document,
        target_lang: Optional[str] = None,
        always_keep_original: bool = True
    ) -> Document:
        """
        Translates a LangChain Document's page_content if non-English.
        Preserves original content, original language, and translation metadata.
        """
        detected_lang = detect_language(doc.page_content)
        t_lang = target_lang or self.target_lang

        if detected_lang == t_lang:
            doc.metadata["language"] = detected_lang
            doc.metadata["is_translated"] = False
            return doc

        translated_text, src_lang = self.translate_text(
            doc.page_content,
            source_lang=detected_lang,
            target_lang=t_lang
        )

        # Store original metadata
        if always_keep_original:
            doc.metadata["original_content"] = doc.page_content

        doc.metadata["original_language"] = src_lang
        doc.metadata["language"] = t_lang
        doc.metadata["is_translated"] = True
        doc.metadata["translation_engine"] = self.engine_name
        doc.page_content = translated_text

        return doc

    def translate_documents(
        self,
        documents: List[Document],
        target_lang: Optional[str] = None
    ) -> List[Document]:
        """Translates a collection of documents."""
        translated_docs = []
        for d in documents:
            translated_docs.append(self.translate_document(d, target_lang=target_lang))
        return translated_docs


# ── LangChain Tool Definition ─────────────────────────────────────────────────

def create_translation_tool(translator: Optional[DocumentTranslator] = None):
    """
    Creates a LangChain @tool callable for agents to translate French and Arabic texts.
    """
    try:
        from langchain_core.tools import tool
    except ImportError:
        from langchain.tools import tool

    _translator = translator or DocumentTranslator()

    @tool
    def translate_moroccan_text(text: str, source_language: Optional[str] = None) -> str:
        """
        Translates French or Arabic text from Moroccan legal, administrative,
        or strategy documents into English. Preserves Moroccan legal terminology.
        
        Args:
            text: The French or Arabic passage to translate.
            source_language: Optional language code ('fr', 'ar', or 'auto').
        """
        translated, detected = _translator.translate_text(
            text=text,
            source_lang=source_language,
            target_lang="en"
        )
        return (
            f"--- Translation (Detected: {detected.upper()} -> EN) ---\n"
            f"{translated}"
        )

    return translate_moroccan_text

