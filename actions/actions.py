from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet
import pymongo
from pymongo import MongoClient
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ActionTrackOrder(Action):

    def name(self) -> Text:
        return "action_track_order"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        # Get order_id from slot
        order_id = tracker.get_slot('order_id')
        
        if not order_id:
            dispatcher.utter_message(text="Please provide a valid order ID.")
            return []
        
        try:
            # Connect to MongoDB
            # Update these connection details as per your MongoDB setup
            client = MongoClient('mongodb://localhost:27017/')
            db = client['order_tracking']
            collection = db['orders']
            
            # Query the database for the order
            order = collection.find_one({"order_id": order_id})
            
            if order:
                status = order.get('status', 'Unknown')
                message = f"Order {order_id} status: {status}"
                dispatcher.utter_message(text=message)
                logger.info(f"Order found: {order_id} - Status: {status}")
            else:
                dispatcher.utter_message(text="Item not found.")
                logger.info(f"Order not found: {order_id}")
            
            # Close the connection
            client.close()
            
        except Exception as e:
            logger.error(f"Database error: {str(e)}")
            dispatcher.utter_message(text="Sorry, I'm having trouble accessing the database. Please try again later.")
        
        return []

class ActionResetOrderSlot(Action):

    def name(self) -> Text:
        return "action_reset_order_slot"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        # Reset the order_id slot
        return [SlotSet("order_id", None)]