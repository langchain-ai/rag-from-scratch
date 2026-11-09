import os
import shutil
import unittest
from langchain_core.documents.base import Document

from morocco_rag.translator import (
    detect_language,
    DocumentTranslator,
    OfflineMockTranslateEngine,
    TranslationCache,
    create_translation_tool,
)


class TestMoroccoTranslation(unittest.TestCase):

    def setUp(self):
        self.test_cache_file = "/tmp/test_translation_cache.json"
        if os.path.exists(self.test_cache_file):
            os.remove(self.test_cache_file)

    def tearDown(self):
        if os.path.exists(self.test_cache_file):
            os.remove(self.test_cache_file)

    def test_language_detection(self):
        french_sample = (
            "Dahir n° 1-09-15 du 22 safar 1430 (18 février 2009) portant promulgation "
            "de la loi n° 09-08 relative à la protection des personnes physiques à l'égard "
            "du traitement des données à caractère personnel."
        )
        arabic_sample = (
            "ظهير شريف رقم 1.09.15 صادر في 22 من صفر 1430 بتنفيذ القانون رقم 09.08 "
            "المتعلق بحماية الأشخاص الذاتيين تجاه معالجة المعطيات ذات الطابع الشخصي."
        )
        english_sample = (
            "Artificial Intelligence in Morocco: Towards Holistic, Responsible and "
            "Sustainable Digital Transformation in Africa."
        )

        self.assertEqual(detect_language(french_sample), "fr")
        self.assertEqual(detect_language(arabic_sample), "ar")
        self.assertEqual(detect_language(english_sample), "en")

    def test_offline_mock_translation(self):
        translator = DocumentTranslator(engine="mock", cache_file=self.test_cache_file)
        french_text = "Loi n° 09-08 relative à la protection des données et cybersécurité au Maroc."
        translated, src_lang = translator.translate_text(french_text)

        self.assertEqual(src_lang, "fr")
        self.assertIn("Law", translated)
        self.assertIn("data protection", translated)
        self.assertIn("cybersecurity", translated)
        self.assertIn("Morocco", translated)

    def test_translation_caching(self):
        translator = DocumentTranslator(engine="mock", cache_file=self.test_cache_file)
        text = "Ministère de la transition numérique et de la réforme de l'administration."

        # First call: populates cache
        trans1, _ = translator.translate_text(text)
        self.assertTrue(os.path.exists(self.test_cache_file))

        # Second call: loads from cache
        trans2, _ = translator.translate_text(text)
        self.assertEqual(trans1, trans2)

        # Inspect cache content directly
        cache = TranslationCache(self.test_cache_file)
        self.assertIsNotNone(cache.get("fr", "en", text))

    def test_translate_document_metadata_preservation(self):
        translator = DocumentTranslator(engine="mock", cache_file=self.test_cache_file)
        raw_french = "Dahir portant promulgation de la loi relative aux services publics."
        doc = Document(
            page_content=raw_french,
            metadata={"source": "Loi_test.pdf", "page": 1, "total_pages": 1}
        )

        translated_doc = translator.translate_document(doc)

        self.assertTrue(translated_doc.metadata["is_translated"])
        self.assertEqual(translated_doc.metadata["original_language"], "fr")
        self.assertEqual(translated_doc.metadata["language"], "en")
        self.assertEqual(translated_doc.metadata["original_content"], raw_french)
        self.assertEqual(translated_doc.metadata["source"], "Loi_test.pdf")
        self.assertIn("Dahir", translated_doc.page_content)

    def test_langchain_tool(self):
        tool = create_translation_tool(DocumentTranslator(engine="mock", cache_file=self.test_cache_file))
        result = tool.invoke({"text": "Loi sur la cybersécurité"})
        self.assertIn("Translation", result)
        self.assertIn("cybersecurity", result.lower())


if __name__ == "__main__":
    unittest.main()

