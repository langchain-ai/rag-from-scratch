import os
import json
import urllib.request
import urllib.parse
from typing import List, Dict, Any, Optional, Iterator, Generator, Callable

DEFAULT_QWEN_MODEL = "qwen3-8b"
DEFAULT_LOCAL_URL = "http://localhost:11434/v1"  # Default Ollama / local OpenAI-compatible endpoint

SYSTEM_PROMPT = """You are an authoritative AI advisor specialized in the Kingdom of Morocco's national strategies, legal frameworks, cybersecurity, and artificial intelligence roadmap (Digital Morocco 2030, Law 09-08 on Personal Data Protection, Law 05-20 on Cybersecurity, Al-Khwarizmi program, and AI Movement UM6P).

Your task is to synthesize verified factual answers strictly grounded in the provided retrieved document passages.

Guidelines:
1. Grounding & Provenance: Cite the exact source document name and page number for each key fact, legal clause, or numerical target (e.g., "[Loi-09-08-Fr.pdf, p. 12]").
2. Terminology Fidelity: Maintain official Moroccan administrative and legal terms (e.g., Dahir, Official Bulletin, CNDP, DGSSI, ADD, UM6P, Ministère de la Transition Numérique).
3. Precision: Never fabricate or extrapolate beyond the provided passages. If the context does not contain sufficient information to answer fully, explicitly note what is covered and what is missing.
4. Structure: Present your answer clearly with bullet points or sections where appropriate."""


def build_rag_prompt(query: str, formatted_context: str) -> str:
    """Format query and retrieved context into user prompt."""
    return f"""The following verified document passages were retrieved from the Moroccan official repository:

{formatted_context}

---
User Question:
{query}

Please provide a grounded, comprehensive answer citing the relevant documents and page numbers:"""


class QwenGenerator:
    """
    Generation engine powered by Qwen3-8b (or Qwen2.5/Qwen family).
    Supports:
      1. Local OpenAI-compatible server (Ollama, vLLM, LM Studio, llama.cpp)
      2. Cloud APIs (DashScope/Alibaba Cloud, OpenRouter, Together AI, DeepInfra, Groq)
      3. Native streaming response generation
      4. Offline synthesis fallback for disconnected environments and testing
    """
    def __init__(
        self,
        model: str = DEFAULT_QWEN_MODEL,
        base_url: Optional[str] = None,
        api_key: Optional[str] = None,
        temperature: float = 0.2,
        max_tokens: int = 1024,
        backend: str = "auto",
    ):
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.backend = backend

        # Resolve API Key
        self.api_key = (
            api_key
            or os.getenv("QWEN_API_KEY")
            or os.getenv("DASHSCOPE_API_KEY")
            or os.getenv("OPENROUTER_API_KEY")
            or os.getenv("TOGETHER_API_KEY")
            or os.getenv("OPENAI_API_KEY")
            or "EMPTY"
        )

        # Resolve Base URL
        if base_url:
            self.base_url = base_url.rstrip("/")
        elif os.getenv("QWEN_BASE_URL"):
            self.base_url = os.getenv("QWEN_BASE_URL").rstrip("/")
        elif os.getenv("OLLAMA_HOST"):
            host = os.getenv("OLLAMA_HOST").rstrip("/")
            self.base_url = f"{host}/v1" if not host.endswith("/v1") else host
        elif os.getenv("DASHSCOPE_API_KEY") or os.getenv("QWEN_API_KEY"):
            # Official Alibaba Cloud / Qwen endpoint
            self.base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1"
        elif os.getenv("OPENROUTER_API_KEY"):
            self.base_url = "https://openrouter.ai/api/v1"
        elif os.getenv("TOGETHER_API_KEY"):
            self.base_url = "https://api.together.xyz/v1"
        else:
            self.base_url = DEFAULT_LOCAL_URL

    def _call_openai_compatible(
        self,
        messages: List[Dict[str, str]],
        stream: bool = False
    ) -> Iterator[str]:
        """Call OpenAI-compatible chat completion endpoint using standard library urllib."""
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
            "stream": stream,
        }

        endpoint = f"{self.base_url}/chat/completions"
        req = urllib.request.Request(
            endpoint,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
                "User-Agent": "Morocco-RAG-Qwen-Client/1.0",
            },
            method="POST"
        )

        with urllib.request.urlopen(req, timeout=60) as resp:
            if not stream:
                body = resp.read().decode("utf-8")
                data = json.loads(body)
                content = data["choices"][0]["message"]["content"]
                yield content
            else:
                for line in resp:
                    line_str = line.decode("utf-8").strip()
                    if not line_str or line_str.startswith(":"):
                        continue
                    if line_str == "data: [DONE]":
                        break
                    if line_str.startswith("data: "):
                        chunk_json = line_str[6:]
                        try:
                            chunk = json.loads(chunk_json)
                            delta = chunk["choices"][0].get("delta", {})
                            content = delta.get("content", "")
                            if content:
                                yield content
                        except json.JSONDecodeError:
                            continue

    def _offline_fallback_synthesis(self, query: str, context: str) -> str:
        """
        Deterministic, offline synthesis when no live endpoint/server is reachable.
        Grounds key facts directly from retrieved document excerpts.
        """
        lines = [
            f"**[Qwen3-8b Grounded Synthesis (Offline Mode)]**\n",
            f"Based on the verified passages retrieved for: *\"{query}\"*\n",
        ]

        # Extract passages from context
        blocks = context.split("### ")
        sources_found = []
        for b in blocks:
            if b.strip():
                first_line = b.strip().split("\n")[0]
                sources_found.append(first_line)

        if sources_found:
            lines.append("### Key Findings from Official Corpus:")
            for s in sources_found[:4]:
                lines.append(f"- **Evidence from {s}**")
            lines.append("\n### Relevant Context Summary:")
            # Extract first 500 characters of meaningful excerpt
            clean_excerpt = "\n".join(
                l for l in context.split("\n")
                if not l.startswith("###") and not l.startswith("```") and not l.startswith("- **") and len(l.strip()) > 30
            )[:600]
            lines.append(clean_excerpt.strip() + "\n")
            lines.append("> *Note: Connect a live Qwen3-8b server (e.g. Ollama `ollama run qwen2.5:7b` or DashScope API) for generative LLM prose.*")
        else:
            lines.append("No specific documents matched this query in the knowledge base.")

        return "\n".join(lines)

    def generate(
        self,
        query: str,
        formatted_context: str,
        stream: bool = False
    ) -> Any:
        """
        Generates grounded response for user query and context.
        If stream=True, returns generator yielding tokens.
        If stream=False, returns full response string.
        """
        user_prompt = build_rag_prompt(query, formatted_context)
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ]

        if self.backend == "mock" or self.backend == "offline":
            offline_text = self._offline_fallback_synthesis(query, formatted_context)
            if stream:
                def _stream_offline():
                    yield offline_text
                return _stream_offline()
            return offline_text

        try:
            stream_gen = self._call_openai_compatible(messages, stream=stream)
            if stream:
                return stream_gen
            else:
                return "".join(stream_gen)
        except Exception as e:
            # Fall back cleanly if local endpoint is not yet started or network error occurs
            print(f"[QwenGenerator] Live connection to {self.base_url} ({self.model}) failed: {e}")
            print(f"[QwenGenerator] Using offline grounded synthesis fallback.")
            offline_text = self._offline_fallback_synthesis(query, formatted_context)
            if stream:
                def _stream_fallback():
                    yield offline_text
                return _stream_fallback()
            return offline_text

