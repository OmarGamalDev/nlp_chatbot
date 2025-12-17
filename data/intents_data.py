import random


class ChatbotDataRepository:
    
    def __init__(self):
        self.training_texts = [
            "when is the lecture",
            "what time is class",
            "class schedule",
            "when do we study",
            "lecture time",
            "what time is the lecture",
            "grades",
            "my marks",
            "what is my score",
            "when are results released",
            "my grade",
            "results",
            "check grades",
            "tell me my marks",
            "hello",
            "hi",
            "hey",
            "good morning",
            "goodbye",
            "bye",
            "see you later"
        ]

        self.training_labels = [
            "lecture_time",
            "lecture_time",
            "lecture_time",
            "lecture_time",
            "lecture_time",
            "lecture_time",
            "grades",
            "grades",
            "grades",
            "grades",
            "grades",
            "grades",
            "grades",
            "grades",
            "greet",
            "greet",
            "greet",
            "greet",
            "bye",
            "bye",
            "bye"
        ]

        self.intent_responses = {
            "lecture_time": [
                "Lecture is on Monday at 10 AM.",
                "Classes are scheduled for Monday at 10:00 AM.",
                "The lecture time is Monday 10 AM."
            ],
            "grades": [
                "Your grades will be announced soon.",
                "Results will be released next week.",
                "Grades are currently being processed and will be available shortly."
            ],
            "greet": [
                "Hello! How can I help you today?",
                "Hi there! Ask me about lecture times or grades.",
                "Hey! I'm here to answer your questions about the course."
            ],
            "bye": [
                "Goodbye! 👋",
                "See you later!",
                "Bye! Feel free to come back anytime."
            ]
        }
    
    def get_training_data(self):
        return self.training_texts, self.training_labels
    
    def get_response_for_intent(self, intent):
        responses = self.intent_responses.get(intent, ["Sorry, I didn't understand."])
        return random.choice(responses)
    
    def get_fallback_response(self):
        return "Sorry, I didn't understand your question. Try asking about lecture times or grades."
