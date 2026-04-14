import os
import unittest

from capture.features.models import train_model
from capture.models.predict import predict
from config import MODEL_PATH


class PipelineTest(unittest.TestCase):
    def test_train_and_predict(self):
        # Ensure model exists (train if needed)
        if os.path.exists(MODEL_PATH):
            os.remove(MODEL_PATH)

        train_model.train_and_save()
        self.assertTrue(os.path.exists(MODEL_PATH))

        # Basic predict call using a sample feature vector
        label = predict([60, 6])
        self.assertIn(label, {"normal", "suspicious", "malicious"})


if __name__ == "__main__":
    unittest.main()
