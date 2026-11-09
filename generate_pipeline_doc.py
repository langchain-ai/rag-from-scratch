#!/usr/bin/env python3
"""
Generates a professional PDF document describing the Morocco RAG Pipeline:
  - Indexing   (Document Loading, Chunking, Embedding, Vector Store)
  - Retrieval  (Hybrid Dense+Sparse, RRF, Parent Resolution, CRAG Re-ranking)
  - Generation (Context Formatting, LLM Integration, Tool API)
"""

from fpdf import FPDF
from datetime import datetime

# ── Colours ──────────────────────────────────────────────────────────────────
DARK   = (30, 30, 45)
ACCENT = (25, 100, 180)
LIGHT  = (240, 244, 250)
WHITE  = (255, 255, 255)
GREY   = (100, 100, 110)
CODE_BG = (235, 238, 245)
H2_CLR = (20, 80, 155)
H3_CLR = (50, 50, 80)
BULLET_CLR = (60, 60, 70)


class PipelinePDF(FPDF):
    """Custom PDF with header, footer, and helper methods."""

    def normalize_text(self, text):
        trans = {
            '─': '-', '═': '=', '├': '+', '└': '+', '│': '|', '┐': '+', '┌': '+', '▼': 'v', '┘': '+', '┬': '+', '✅': '[OK]'
        }
        for k, v in trans.items():
            text = text.replace(k, v)
        return super().normalize_text(text)

    def header(self):
        if self.page_no() == 1:
            return  # title page has its own layout
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(*GREY)
        self.cell(0, 8, "Morocco RAG Pipeline -- Technical Documentation", align="L")
        self.ln(2)
        self.set_draw_color(*ACCENT)
        self.set_line_width(0.4)
        self.line(10, 14, 200, 14)
        self.ln(6)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(*GREY)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    # ── helpers ──────────────────────────────────────────────────────────────
    def section_title(self, num, title):
        """Large section heading (H1)."""
        self.ln(6)
        self.set_font("Helvetica", "B", 18)
        self.set_text_color(*ACCENT)
        self.cell(0, 12, f"{num}.  {title}", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(*ACCENT)
        self.set_line_width(0.6)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

    def sub_heading(self, title):
        """Sub-section heading (H2)."""
        self.ln(3)
        self.set_font("Helvetica", "B", 13)
        self.set_text_color(*H2_CLR)
        self.cell(0, 9, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def sub_sub_heading(self, title):
        """Tertiary heading (H3)."""
        self.ln(2)
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(*H3_CLR)
        self.cell(0, 8, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def body(self, text):
        """Normal paragraph text."""
        self.set_font("Helvetica", "", 10)
        self.set_text_color(*DARK)
        self.multi_cell(0, 5.5, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def bullet(self, text):
        """Indented bullet point."""
        self.set_font("Helvetica", "", 10)
        self.set_text_color(*BULLET_CLR)
        self.set_x(self.l_margin + 4)
        self.multi_cell(self.epw - 4, 5.5, f"-  {text}", new_x="LMARGIN", new_y="NEXT")

    def code_block(self, code, lang="python"):
        """Light-background code block."""
        self.ln(1)
        self.set_fill_color(*CODE_BG)
        self.set_font("Courier", "", 8.5)
        self.set_text_color(40, 40, 60)
        for line in code.strip().split("\n"):
            self.cell(0, 4.5, f"  {line}", fill=True, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def key_value_row(self, key, value):
        """Two-column key -> value row."""
        self.set_font("Helvetica", "B", 9.5)
        self.set_text_color(*H3_CLR)
        self.cell(55, 5.5, key)
        self.set_font("Helvetica", "", 9.5)
        self.set_text_color(*DARK)
        self.multi_cell(self.epw - 55, 5.5, value, new_x="LMARGIN", new_y="NEXT")

    def info_box(self, text):
        """Highlighted information box."""
        self.ln(1)
        self.set_fill_color(*LIGHT)
        self.set_draw_color(*ACCENT)
        self.set_line_width(0.3)
        x, y = self.get_x(), self.get_y()
        self.rect(x, y, 190, 18, style="DF")
        self.set_xy(x + 3, y + 2)
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(*ACCENT)
        self.multi_cell(184, 4.5, text)
        self.set_y(y + 20)


def build_pdf(output_path: str = "Morocco_RAG_Pipeline_Documentation.pdf"):
    pdf = PipelinePDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # ═══════════════════════════════════════════════════════════════════════
    # TITLE PAGE
    # ═══════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.ln(40)
    pdf.set_font("Helvetica", "B", 28)
    pdf.set_text_color(*ACCENT)
    pdf.cell(0, 14, "Morocco RAG Pipeline", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 16)
    pdf.set_text_color(*DARK)
    pdf.cell(0, 10, "Technical Documentation", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(6)
    pdf.set_draw_color(*ACCENT)
    pdf.set_line_width(0.8)
    pdf.line(60, pdf.get_y(), 150, pdf.get_y())
    pdf.ln(10)
    pdf.set_font("Helvetica", "", 12)
    pdf.set_text_color(*GREY)
    pdf.cell(0, 8, "Indexing  |  Retrieval  |  Generation", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(6)
    pdf.set_font("Helvetica", "I", 11)
    pdf.cell(0, 8, "Hybrid Dense + Sparse Search  |  Reciprocal Rank Fusion  |  Corrective RAG", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(30)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(*DARK)
    pdf.cell(0, 6, f"Generated: {datetime.now().strftime('%B %d, %Y  |  %H:%M')}", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "Corpus: 38 PDF documents  |  ~1,337 pages  |  Morocco AI & Digital Policy", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "Author: Nathan W. Hamilton", align="C", new_x="LMARGIN", new_y="NEXT")

    # ═══════════════════════════════════════════════════════════════════════
    # TABLE OF CONTENTS
    # ═══════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 20)
    pdf.set_text_color(*ACCENT)
    pdf.cell(0, 12, "Table of Contents", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    toc = [
        ("1", "Pipeline Overview", "3"),
        ("2", "Stage 1 -- Indexing", "4"),
        ("  2.1", "Document Loading (Dual-Mode PDF Extraction)", "4"),
        ("  2.2", "Multi-Representation Chunking", "5"),
        ("  2.3", "Embedding Generation", "6"),
        ("  2.4", "Vector Store Persistence", "6"),
        ("3", "Stage 2 -- Retrieval", "7"),
        ("  3.1", "Dense Semantic Search (Chroma)", "7"),
        ("  3.2", "Sparse Lexical Search (BM25)", "8"),
        ("  3.3", "Cross-Lingual Query Expansion", "8"),
        ("  3.4", "Reciprocal Rank Fusion (RRF)", "9"),
        ("  3.5", "Parent Context Resolution", "9"),
        ("  3.6", "Corrective RAG (CRAG) Re-Ranking", "10"),
        ("4", "Stage 3 -- Generation", "11"),
        ("  4.1", "Context Formatting with Citations", "11"),
        ("  4.2", "LangChain Tool Integration", "11"),
        ("5", "Architecture Summary", "12"),
        ("6", "Technologies & Dependencies", "12"),
    ]
    for num, title, _pg in toc:
        bold = not num.startswith(" ")
        pdf.set_font("Helvetica", "B" if bold else "", 11 if bold else 10)
        pdf.set_text_color(*DARK if bold else GREY)
        indent = 0 if bold else 8
        pdf.set_x(10 + indent)
        pdf.cell(0, 7, f"{num.strip()}   {title}", new_x="LMARGIN", new_y="NEXT")

    # ═══════════════════════════════════════════════════════════════════════
    # 1. PIPELINE OVERVIEW
    # ═══════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("1", "Pipeline Overview")
    pdf.body(
        "The Morocco RAG Pipeline is a Retrieval-Augmented Generation system purpose-built for accurate "
        "document retrieval over a corpus of 38 official Moroccan government PDFs covering AI strategy, "
        "cybersecurity legislation, data privacy law, digital transformation policy, and related UNESCO "
        "and African Union frameworks."
    )
    pdf.body(
        "The pipeline prioritizes retrieval accuracy over speed, implementing six layered techniques "
        "drawn from the LangChain 'RAG From Scratch' tutorial series (Notebooks 1-18):"
    )
    pdf.bullet("Dual-mode PDF extraction with Apple Vision OCR fallback for scanned pages")
    pdf.bullet("Multi-representation parent/child chunking (Notebook 12) for precision + context")
    pdf.bullet("Local ONNX-accelerated embeddings (BAAI/bge-small-en-v1.5) -- zero API cost")
    pdf.bullet("Hybrid retrieval combining dense semantic search and BM25 keyword search")
    pdf.bullet("Reciprocal Rank Fusion (RRF, k=60) to merge ranked lists (Notebooks 5-6)")
    pdf.bullet("Corrective RAG (CRAG) relevance grading to suppress noise (Notebooks 15-16)")
    pdf.ln(2)
    pdf.info_box(
        "Key design goal: Every retrieved passage must be traceable to an exact source document "
        "name, page number, and extraction method (text vs. OCR)."
    )

    # ═══════════════════════════════════════════════════════════════════════
    # 2. INDEXING
    # ═══════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("2", "Stage 1 -- Indexing")
    pdf.body(
        "The indexing stage transforms 38 raw PDF files (~150 MB) into a searchable, persistent "
        "vector store and keyword index. It runs once (or on demand with --reindex) and produces "
        "~3,300 parent chunks, ~11,200 child chunks, and a Chroma SQLite database."
    )

    # 2.1 Document Loading
    pdf.sub_heading("2.1  Document Loading -- Dual-Mode PDF Extraction")
    pdf.body(
        "Each PDF is processed page-by-page using PyMuPDF (fitz). The loader implements a "
        "dual-mode extraction strategy to handle the mix of digital-native and scanned documents "
        "in the corpus:"
    )
    pdf.sub_sub_heading("Primary Mode: PyMuPDF Text Extraction")
    pdf.body(
        "PyMuPDF's get_text() extracts embedded text from digitally-authored PDFs. This covers "
        "the majority of documents such as laws, UN reports, and strategy publications."
    )
    pdf.sub_sub_heading("Fallback Mode: Apple Vision OCR")
    pdf.body(
        "When a page yields fewer than 60 characters of text (configurable via min_text_thresh), "
        "the loader renders the page to a 150-DPI pixmap and passes it to Apple's native Vision "
        "framework (VNRecognizeTextRequest). Key features of the OCR fallback:"
    )
    pdf.bullet("Hardware-accelerated on Apple Silicon via the Neural Engine")
    pdf.bullet("Bilingual recognition: English (en-US) and French (fr-FR) for Moroccan policy documents")
    pdf.bullet("Language correction enabled for improved accuracy on legal terminology")
    pdf.bullet("Graceful degradation: if Vision framework is unavailable, OCR is skipped")

    pdf.sub_sub_heading("Text Cleaning")
    pdf.body(
        "All extracted text passes through a cleaning pipeline that:"
    )
    pdf.bullet("Rejoins hyphenated words broken across lines (e.g. 'tech-nology' -> 'technology')")
    pdf.bullet("Normalizes whitespace (multiple spaces -> single space)")
    pdf.bullet("Collapses excessive line breaks (3+ newlines -> 2)")
    pdf.ln(1)
    pdf.sub_sub_heading("Metadata Tracking")
    pdf.body(
        "Each extracted page is stored as a LangChain Document object with rich metadata:"
    )
    pdf.code_block(
        'metadata = {\n'
        '    "source":      "DigitalMorroco2030.pdf",\n'
        '    "file_path":   "Morroco/DigitalMorroco2030.pdf",\n'
        '    "page":        5,\n'
        '    "total_pages": 15,\n'
        '    "is_ocr":      True,   # whether OCR fallback was used\n'
        '    "char_count":  1247,\n'
        '}'
    )

    # 2.2 Chunking
    pdf.add_page()
    pdf.sub_heading("2.2  Multi-Representation Chunking")
    pdf.body(
        "Following the approach demonstrated in RAG From Scratch Notebook 12 (Multi-Representation "
        "Indexing), the pipeline splits each page into a two-tier hierarchy:"
    )
    pdf.sub_sub_heading("Parent Chunks (Context Preserving)")
    pdf.key_value_row("Chunk Size:", "1,500 characters")
    pdf.key_value_row("Overlap:", "200 characters")
    pdf.key_value_row("Separators:", '"\\n\\n", "\\n", "Article ", "Chapitre ", ". ", " "')
    pdf.body(
        "Parent chunks are large enough to preserve full legal clauses, article texts, and "
        "explanatory paragraphs. The custom separators 'Article' and 'Chapitre' respect the "
        "structure of French-language Moroccan legislation."
    )
    pdf.sub_sub_heading("Child Chunks (Retrieval Optimized)")
    pdf.key_value_row("Chunk Size:", "450 characters")
    pdf.key_value_row("Overlap:", "80 characters")
    pdf.key_value_row("Separators:", '"\\n\\n", "\\n", ". ", "; ", " "')
    pdf.body(
        "Child chunks are smaller and more focused, optimized for high-precision embedding "
        "similarity matching. Each child chunk is linked to its parent via a UUID parent_id, "
        "enabling parent context resolution at retrieval time."
    )
    pdf.ln(1)
    pdf.body(
        "The splitter uses LangChain's RecursiveCharacterTextSplitter, which tries each "
        "separator in order and falls back to the next if the chunk exceeds the target size."
    )
    pdf.info_box(
        "Result: ~1,337 raw pages -> ~3,304 parent chunks -> ~11,200 child chunks. "
        "Each child retains its parent_id for context resolution during retrieval."
    )

    # 2.3 Embeddings
    pdf.sub_heading("2.3  Embedding Generation")
    pdf.body(
        "Child chunks are embedded using the BAAI/bge-small-en-v1.5 model via the FastEmbed "
        "library. This provides:"
    )
    pdf.bullet("Local execution via ONNX Runtime -- no API keys, no cost, no network latency")
    pdf.bullet("384-dimensional dense vectors, optimized for English retrieval tasks")
    pdf.bullet("Hardware acceleration on Apple Silicon (via CoreML/ANE ONNX providers)")
    pdf.bullet("Automatic model download and caching from HuggingFace Hub")
    pdf.ln(1)
    pdf.body(
        "The embedding wrapper implements LangChain's Embeddings interface (embed_documents "
        "and embed_query) so it integrates seamlessly with Chroma and other LangChain components."
    )
    pdf.code_block(
        "# Default: local FastEmbed (zero-cost)\n"
        "embeddings = LocalFastEmbedWrapper(model_name='BAAI/bge-small-en-v1.5')\n\n"
        "# Optional: OpenAI text-embedding-3-small (requires OPENAI_API_KEY)\n"
        "embeddings = get_embeddings(provider='openai')"
    )

    # 2.4 Vector Store
    pdf.sub_heading("2.4  Vector Store Persistence")
    pdf.body(
        "The ~11,200 child chunk embeddings are stored in ChromaDB with SQLite-backed "
        "persistence at morocco_vectorstore/. Additionally, two pickle files cache the "
        "parent store and child document list for fast reloading:"
    )
    pdf.code_block(
        "morocco_vectorstore/\n"
        "├── chroma.sqlite3                    # ~62 MB Chroma vector database\n"
        "├── <uuid>/                           # HNSW index binary files\n"
        "│   ├── data_level0.bin\n"
        "│   ├── header.bin\n"
        "│   ├── index_metadata.pickle\n"
        "│   ├── length.bin\n"
        "│   └── link_lists.bin\n"
        "├── parent_store.pkl                  # Dict[parent_id -> parent Document]\n"
        "└── child_docs.pkl                    # List of all child Documents"
    )
    pdf.body(
        "On subsequent runs, the pipeline detects the existing index and loads it from disk "
        "instead of re-processing all PDFs. A --reindex flag forces a full rebuild."
    )

    # ═══════════════════════════════════════════════════════════════════════
    # 3. RETRIEVAL
    # ═══════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("3", "Stage 2 -- Retrieval")
    pdf.body(
        "The retrieval stage is the core of the pipeline and implements a six-step process "
        "designed to maximize document retrieval accuracy. For each user query, it executes "
        "two independent search strategies, fuses their results, resolves to full context, "
        "and grades every passage for relevance."
    )

    # 3.1 Dense Search
    pdf.sub_heading("3.1  Dense Semantic Search (Chroma)")
    pdf.body(
        "The query is embedded using the same BGE-small model used during indexing, then "
        "compared against all ~11,200 child chunk vectors using cosine similarity in Chroma's "
        "HNSW index. The top fetch_k (default: 5× top_k) results are returned with their "
        "distance scores."
    )
    pdf.body(
        "Dense search excels at finding semantically related passages even when they use "
        "different vocabulary than the query (e.g. finding content about 'data protection' "
        "when the query asks about 'privacy regulation')."
    )
    pdf.code_block(
        "# Dense retrieval -- semantic similarity\n"
        "results = vectorstore.similarity_search_with_score(query, k=fetch_k)"
    )

    # 3.2 Sparse Search
    pdf.sub_heading("3.2  Sparse Lexical Search (BM25)")
    pdf.body(
        "Simultaneously, the query is tokenized and run against a BM25Okapi index built "
        "over all child chunks. BM25 (Best Match 25) is a probabilistic ranking function "
        "that scores documents based on term frequency, inverse document frequency, and "
        "document length normalization."
    )
    pdf.body(
        "Sparse search excels at exact keyword matching -- critical for legal document "
        "retrieval where specific law numbers (e.g. '09-08', '05-20'), institution names "
        "(e.g. 'CNDP', 'DGSSI'), and technical terms must be matched precisely."
    )
    pdf.sub_sub_heading("Custom Tokenizer")
    pdf.body(
        "A specialized tokenizer preserves legal numbers and hyphenated codes that would "
        "normally be split or discarded:"
    )
    pdf.code_block(
        "def tokenize_for_bm25(text: str) -> List[str]:\n"
        "    text = text.lower()\n"
        "    # Preserves: '09-08', 'loi-09-08', 'CNDP', '2030'\n"
        "    tokens = re.findall(r'[a-z0-9]+(?:-[a-z0-9]+)*', text)\n"
        "    return tokens"
    )

    # 3.3 Cross-Lingual
    pdf.sub_heading("3.3  Cross-Lingual Query Expansion")
    pdf.body(
        "Since the Morocco corpus contains both English and French documents, the BM25 "
        "search augments query tokens with known cross-lingual synonyms and transliterations. "
        "This is essential for retrieving French-language laws when queries are in English "
        "(and vice versa)."
    )
    pdf.body("Examples of synonym mappings maintained in the pipeline:")
    pdf.code_block(
        'CROSS_LINGUAL_SYNONYMS = {\n'
        '    "morocco":       ["maroc", "moroccan", "royaume"],\n'
        '    "law":           ["loi", "dahir"],\n'
        '    "cybersecurity": ["cybersecurite", "cybersécurité"],\n'
        '    "education":     ["enseignement", "formation"],\n'
        '    "health":        ["sante", "santé"],\n'
        '    "data":          ["donnees", "données"],\n'
        '    ...\n'
        '}'
    )

    # 3.4 RRF
    pdf.add_page()
    pdf.sub_heading("3.4  Reciprocal Rank Fusion (RRF)")
    pdf.body(
        "The dense and sparse result lists are merged using Reciprocal Rank Fusion, the "
        "technique demonstrated in RAG From Scratch Notebooks 5-6. RRF combines two or more "
        "ranked lists without requiring score normalization, using the formula:"
    )
    pdf.ln(1)
    pdf.set_font("Courier", "B", 11)
    pdf.set_text_color(*ACCENT)
    pdf.cell(0, 8, "    RRF_score(d)  =  SUM  weight_i  *  1 / (k + rank_i(d))", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(*DARK)
    pdf.body(
        "Where k=60 (the standard RRF constant), weight is 0.5 for both dense and sparse "
        "(equal weighting), and rank_i(d) is the 1-indexed position of document d in each list."
    )
    pdf.body(
        "This approach is robust because a document that appears in both retrieval lists receives "
        "a higher fused score, while a document that ranks highly in only one list still "
        "contributes meaningfully. The fusion is rank-based, not score-based, so it avoids "
        "the problem of incomparable score scales between embedding distance and BM25 scores."
    )
    pdf.key_value_row("RRF Constant (k):", "60")
    pdf.key_value_row("Dense Weight:", "0.5")
    pdf.key_value_row("Sparse Weight:", "0.5")
    pdf.key_value_row("Candidate Pool:", "3x top_k from each search -> fused -> top_k output")

    # 3.5 Parent Resolution
    pdf.sub_heading("3.5  Parent Context Resolution")
    pdf.body(
        "After RRF ranking, each matched child chunk is resolved back to its parent chunk "
        "using the parent_id stored in the child's metadata. This is the Multi-Representation "
        "Indexing pattern from Notebook 12:"
    )
    pdf.bullet("Search is performed on small, focused child chunks (450 chars) for precision")
    pdf.bullet("Results are expanded to full parent chunks (1,500 chars) for context")
    pdf.bullet("Deduplication by parent_id prevents the same passage from appearing multiple times")
    pdf.ln(1)
    pdf.body(
        "This design means the user sees rich, contextualized passages (with full legal articles, "
        "complete strategy objectives, etc.) while the search index operates on tightly-scoped "
        "embedding targets. It is the key technique for balancing precision and recall."
    )

    # 3.6 CRAG
    pdf.sub_heading("3.6  Corrective RAG (CRAG) Re-Ranking")
    pdf.body(
        "The final retrieval step implements Corrective Retrieval-Augmented Generation (CRAG) "
        "from Notebook 16. Each retrieved passage is scored on a multi-signal relevance model "
        "and assigned a grade:"
    )
    pdf.sub_sub_heading("Confidence Score Computation")
    pdf.body("Four signals are combined into a unified confidence score (0.0-1.0):")
    pdf.ln(1)
    pdf.bullet("Term Coverage (45%% weight): Fraction of query keywords found in the passage, "
               "with cross-lingual synonym matching")
    pdf.bullet("RRF Base Score (variable): The raw RRF score scaled to the 0.0-1.0 range")
    pdf.bullet("Special Token Boost (20%% max): Extra weight for matches on numeric identifiers "
               "and long entity names (e.g. law numbers, institution acronyms)")
    pdf.bullet("Term Density (20%% max): Frequency of query terms in the first 800 characters, "
               "rewarding concentrated relevance")

    pdf.sub_sub_heading("Relevance Grades")
    pdf.body("Based on the confidence score, each passage receives a CRAG grade:")
    pdf.code_block(
        "if confidence >= 0.50:  ->  'HIGH RELEVANCE'\n"
        "if confidence >= 0.25:  ->  'MODERATE RELEVANCE'\n"
        "if confidence <  0.25:  ->  'LOW RELEVANCE / NOISE'  (filtered out)"
    )
    pdf.body(
        "When filter_irrelevant=True (the default), passages graded as LOW RELEVANCE / NOISE "
        "are suppressed from the final output. This prevents hallucination-prone context from "
        "reaching the generation stage."
    )
    pdf.info_box(
        "Bilingual support: The CRAG grader maintains English and French stopword lists and "
        "cross-lingual synonym maps, so a query in English can match content in French and "
        "vice versa without penalty."
    )

    # ═══════════════════════════════════════════════════════════════════════
    # 4. GENERATION
    # ═══════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("4", "Stage 3 -- Generation")
    pdf.body(
        "The generation stage formats verified retrieved passages into structured, citation-rich "
        "context ready for consumption by any LLM. The pipeline separates retrieval from "
        "generation, allowing the generation model to be swapped independently."
    )

    # 4.1 Context Formatting
    pdf.sub_heading("4.1  Context Formatting with Citations")
    pdf.body(
        "The format_context_for_generation() method transforms retrieved results into a "
        "markdown-structured prompt context with full provenance:"
    )
    pdf.code_block(
        "### [Document 1] DigitalMorroco2030.pdf (Page 5 of 15)\n"
        "- **Relevance Grade**: HIGH RELEVANCE (Confidence: 0.87)\n"
        "- **Matched Terms**: strategic, objectives, digital, morocco, 2030\n"
        "```text\n"
        "OBJECTIVES\n"
        "Digitize public services...\n"
        "```"
    )
    pdf.body(
        "Each formatted block includes the source document filename, exact page number, "
        "total page count, CRAG relevance grade, confidence score, and the list of query "
        "terms that matched. This structure enables the LLM to generate cited, grounded "
        "responses."
    )

    # 4.2 Tool Integration
    pdf.sub_heading("4.2  LangChain Tool Integration")
    pdf.body(
        "The pipeline exposes itself as a LangChain-compatible tool via the as_tool() method, "
        "which wraps the retrieval + formatting pipeline in a @tool decorator. This allows "
        "any LangChain agent (created via create_agent or LangGraph) to use it directly:"
    )
    pdf.code_block(
        "from morocco_rag import MoroccoRAGPipeline\n\n"
        "pipeline = MoroccoRAGPipeline(docs_dir='Morroco')\n"
        "pipeline.index()\n\n"
        "# Use as a standalone retriever\n"
        "results = pipeline.retrieve('What is Law 09-08?', top_k=4)\n\n"
        "# Or wrap as a LangChain tool for an agent\n"
        "morocco_tool = pipeline.as_tool()\n"
        "agent = create_agent(model, tools=[morocco_tool])"
    )
    pdf.body(
        "The tool's docstring is designed for LLM consumption, describing the types of "
        "queries it can answer (AI policy, cybersecurity laws, digital strategy, etc.) "
        "so the agent knows when to invoke it."
    )

    # 4.3 Qwen3-8b Generation
    pdf.sub_heading("4.3  Grounded Generation with Qwen3-8b")
    pdf.body(
        "For final answer generation, the pipeline connects to Qwen3-8b via QwenGenerator. "
        "The generator formats verified passages with precise citations and invokes Qwen3-8b "
        "using OpenAI-compatible endpoints (Ollama, vLLM, LM Studio, or DashScope cloud API):"
    )
    pdf.code_block(
        "# End-to-end question answering with Qwen3-8b\n"
        "answer = pipeline.answer('What are the GDP targets of Morocco AI 2030?')\n\n"
        "# Or structured result with full citations\n"
        "result = pipeline.generate('What is Law 05-20?', stream=False)\n"
        "print(result['answer'])\n"
        "print(result['citations'])"
    )
    pdf.body(
        "The generator enforces strict grounding: every factual claim is tethered to official "
        "document names and page numbers, preserving Moroccan legal and institutional terminology."
    )

    # ═══════════════════════════════════════════════════════════════════════
    # 5. ARCHITECTURE SUMMARY
    # ═══════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("5", "Architecture Summary")
    pdf.body("The complete pipeline follows this data flow:")
    pdf.ln(2)
    pdf.code_block(
        "                        ┌──────────────────────────────────────────┐\n"
        "                        │           38 PDF Documents               │\n"
        "                        │          (~150 MB, EN + FR)               │\n"
        "                        └────────────────┬─────────────────────────┘\n"
        "                                         │\n"
        "                        ┌────────────────▼─────────────────────────┐\n"
        "     INDEXING           │  1. PyMuPDF Text + Apple Vision OCR      │\n"
        "                        │  2. Text Cleaning & Normalization         │\n"
        "                        │  3. Parent/Child Chunking (1500/450)      │\n"
        "                        │  4. BGE-small Embedding (FastEmbed/ONNX)  │\n"
        "                        │  5. Chroma Vector Store + BM25 Index      │\n"
        "                        └────────────────┬─────────────────────────┘\n"
        "                                         │\n"
        "                        ┌────────────────▼─────────────────────────┐\n"
        "                        │            User Query                     │\n"
        "                        └───────┬──────────────────┬───────────────┘\n"
        "                                │                  │\n"
        "                   ┌────────────▼────┐   ┌────────▼────────────┐\n"
        "    RETRIEVAL      │  Dense Search    │   │  BM25 + Synonyms   │\n"
        "                   │  (Chroma/HNSW)   │   │  (Cross-Lingual)   │\n"
        "                   └────────┬─────────┘   └────────┬───────────┘\n"
        "                            │                      │\n"
        "                   ┌────────▼──────────────────────▼───────────┐\n"
        "                   │     Reciprocal Rank Fusion (k=60)         │\n"
        "                   └────────────────────┬──────────────────────┘\n"
        "                                        │\n"
        "                   ┌────────────────────▼──────────────────────┐\n"
        "                   │     Parent Context Resolution              │\n"
        "                   │     (Child -> Parent via parent_id)         │\n"
        "                   └────────────────────┬──────────────────────┘\n"
        "                                        │\n"
        "                   ┌────────────────────▼──────────────────────┐\n"
        "                   │     CRAG Relevance Grading & Filtering     │\n"
        "                   │     (HIGH / MODERATE / LOW -> filter)       │\n"
        "                   └────────────────────┬──────────────────────┘\n"
        "                                        │\n"
        "                        ┌───────────────▼──────────────────────┐\n"
        "    GENERATION          │  Cited Context -> LLM (GPT / local)   │\n"
        "                        └─────────────────────────────────────┘"
    )

    # ═══════════════════════════════════════════════════════════════════════
    # 6. TECHNOLOGIES
    # ═══════════════════════════════════════════════════════════════════════
    pdf.section_title("6", "Technologies & Dependencies")
    pdf.ln(1)
    techs = [
        ("PDF Extraction", "PyMuPDF (fitz) >= 1.24.0"),
        ("OCR Fallback", "Apple Vision Framework (VNRecognizeTextRequest)"),
        ("Text Chunking", "LangChain RecursiveCharacterTextSplitter"),
        ("Embeddings", "BAAI/bge-small-en-v1.5 via FastEmbed (ONNX Runtime)"),
        ("Vector Store", "ChromaDB >= 0.5.0 with SQLite persistence"),
        ("Keyword Search", "rank_bm25 (BM25Okapi) >= 0.2.2"),
        ("Framework", "LangChain >= 0.2.0, langchain-core, langchain-chroma"),
        ("Generation LLM", "Qwen3-8b (via Ollama / vLLM / DashScope / OpenAI-compatible API)"),
        ("Language", "Python 3.11+"),
        ("Platform", "macOS (Apple Silicon optimized)"),
    ]
    for key, val in techs:
        pdf.key_value_row(f"{key}:", val)
        pdf.ln(0.5)

    # ── Save ─────────────────────────────────────────────────────────────
    pdf.output(output_path)
    print(f"\n✅ PDF generated successfully: {output_path}")
    print(f"   Pages: {pdf.page_no()}")
    return output_path


if __name__ == "__main__":
    build_pdf()
