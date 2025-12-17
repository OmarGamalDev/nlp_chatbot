import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import LabelEncoder


class NLPPreprocessor:
    
    @staticmethod
    def preprocess(text):
        text = text.lower().strip()
        text = re.sub(r"[^a-z0-9\s]", "", text)
        return text


class ChatbotMLModel:
    
    def __init__(self, data_repository, preprocessor):
        self.data_repository = data_repository
        self.preprocessor = preprocessor
        self.vectorizer = TfidfVectorizer()
        self.label_encoder = LabelEncoder()
        self.classifier = None
        self.model_accuracy = 0.0
        self.confidence_threshold = 0.5
        
    def train(self):
        X, y = self.data_repository.get_training_data()
        X_clean = [self.preprocessor.preprocess(text) for text in X]
        X_vectorized = self.vectorizer.fit_transform(X_clean).toarray()
        y_encoded = self.label_encoder.fit_transform(y)
        
        self.classifier = MLPClassifier(
            hidden_layer_sizes=(16, 8),
            activation='relu',
            solver='adam',
            max_iter=500,
            random_state=42
        )
        self.classifier.fit(X_vectorized, y_encoded)
        self.model_accuracy = self.classifier.score(X_vectorized, y_encoded) * 100
        
        return self.model_accuracy
    
    def predict(self, text):
        processed_text = self.preprocessor.preprocess(text)
        X_test = self.vectorizer.transform([processed_text]).toarray()
        probabilities = self.classifier.predict_proba(X_test)[0]
        confidence = max(probabilities)
        
        if confidence < self.confidence_threshold:
            return self.data_repository.get_fallback_response()
        
        prediction = self.classifier.predict(X_test)[0]
        intent = self.label_encoder.inverse_transform([prediction])[0]
        
        return self.data_repository.get_response_for_intent(intent)
    
    def get_accuracy(self):
        return self.model_accuracy
