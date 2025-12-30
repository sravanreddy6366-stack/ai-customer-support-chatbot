from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

class ActionFallback(Action):
    def name(self):
        return "action_fallback"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text="I'm connecting you to our AI assistant.")
        return []
