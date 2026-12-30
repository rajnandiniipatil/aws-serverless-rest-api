import json
import unittest

from lambda_src import lambda_handler


class LambdaHandlerTests(unittest.TestCase):
    def test_greets_name_from_query_string(self):
        response = lambda_handler(
            {"queryStringParameters": {"name": "Ada"}}, None
        )

        self.assertEqual(response["statusCode"], 200)
        self.assertEqual(json.loads(response["body"]), {"message": "Hello, Ada!"})

    def test_defaults_to_world_when_query_is_missing(self):
        response = lambda_handler({}, None)

        self.assertEqual(json.loads(response["body"]), {"message": "Hello, world!"})

    def test_blank_name_defaults_to_world(self):
        response = lambda_handler({"queryStringParameters": {"name": "  "}}, None)

        self.assertEqual(json.loads(response["body"]), {"message": "Hello, world!"})


if __name__ == "__main__":
    unittest.main()
