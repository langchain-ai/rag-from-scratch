import unittest
from morocco_rag.generator import QwenGenerator, build_rag_prompt, DEFAULT_QWEN_MODEL


class TestQwenGenerator(unittest.TestCase):

    def test_generator_initialization(self):
        generator = QwenGenerator()
        self.assertEqual(generator.model, DEFAULT_QWEN_MODEL)
        self.assertEqual(generator.temperature, 0.2)
        self.assertTrue(generator.base_url.startswith("http"))

    def test_custom_model_and_endpoint(self):
        generator = QwenGenerator(
            model="qwen3-8b-instruct",
            base_url="http://127.0.0.1:8000/v1",
            api_key="test-key"
        )
        self.assertEqual(generator.model, "qwen3-8b-instruct")
        self.assertEqual(generator.base_url, "http://127.0.0.1:8000/v1")
        self.assertEqual(generator.api_key, "test-key")

    def test_build_rag_prompt(self):
        query = "What is Law 09-08?"
        context = "### [Document 1] Loi-09-08-Fr.pdf (Page 1 of 29)\nLaw on data protection."
        prompt = build_rag_prompt(query, context)

        self.assertIn("User Question:\nWhat is Law 09-08?", prompt)
        self.assertIn("Loi-09-08-Fr.pdf", prompt)

    def test_offline_fallback_generation(self):
        generator = QwenGenerator(backend="offline")
        query = "What are the job targets of Morocco AI 2030?"
        context = (
            "### [Document 1] Morocco Moves AI Strategy Into Implementation.pdf (Page 1 of 2)\n"
            "- **Relevance Grade**: HIGH RELEVANCE (Confidence: 0.92)\n"
            "```text\n"
            "The roadmap aims by 2030 to generate 100 billion dirhams ($10 billion) in added value "
            "for the country's GDP, create 50,000 direct and indirect jobs, and train 200,000 AI talents.\n"
            "```"
        )

        response = generator.generate(query=query, formatted_context=context, stream=False)

        self.assertIsInstance(response, str)
        self.assertIn("Qwen3-8b Grounded Synthesis", response)
        self.assertIn("Morocco Moves AI Strategy", response)

    def test_streaming_generation(self):
        generator = QwenGenerator(backend="offline")
        query = "What is Law 05-20?"
        context = "### [Document 1] loi_05-20_cybersecurite_fr.pdf (Page 1 of 7)\nCybersecurity rules."

        stream = generator.generate(query=query, formatted_context=context, stream=True)
        tokens = list(stream)

        self.assertTrue(len(tokens) > 0)
        full_text = "".join(tokens)
        self.assertIn("Qwen3-8b Grounded Synthesis", full_text)


if __name__ == "__main__":
    unittest.main()

