import tkinter as tk
from data import ChatbotDataRepository
from models import NLPPreprocessor, ChatbotMLModel
from view import ChatbotView
from controller import ChatbotController


def create_and_run_application():
    data_repository = ChatbotDataRepository()
    preprocessor = NLPPreprocessor()
    ml_model = ChatbotMLModel(data_repository, preprocessor)

    print("Training ML Model...")
    model_accuracy = ml_model.train()
    print(f"Model trained successfully! Accuracy: {model_accuracy:.2f}%")

    print("Initializing GUI...")
    root = tk.Tk()
    view = ChatbotView(root, model_accuracy)

    print("Initializing Controller...")
    controller = ChatbotController(view, ml_model)

    print("Starting application...")
    print("-" * 50)
    controller.run()


if __name__ == "__main__":
    print("=" * 50)
    print("Deep Learning Chatbot")
    print("=" * 50)
    create_and_run_application()
