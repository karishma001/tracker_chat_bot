#!/usr/bin/env python3
"""
Script to set up MongoDB with sample order data
"""
import pymongo
from pymongo import MongoClient
import sys

def setup_mongodb():
    try:
        # Connect to MongoDB
        client = MongoClient('mongodb://localhost:27017/')
        
        # Create or get database
        db = client['order_tracking']
        
        # Create or get collection
        collection = db['orders']
        
        # Sample order data
        sample_orders = [
            {
                "order_id": "ORD123",
                "status": "Shipped",
                "customer_name": "John Doe",
                "product": "Laptop",
                "date_ordered": "2024-01-15"
            },
            {
                "order_id": "ORD456", 
                "status": "Processing",
                "customer_name": "Jane Smith",
                "product": "Mobile Phone",
                "date_ordered": "2024-01-16"
            },
            {
                "order_id": "ORD789",
                "status": "Delivered",
                "customer_name": "Mike Johnson",
                "product": "Headphones",
                "date_ordered": "2024-01-14"
            },
            {
                "order_id": "ORDER001",
                "status": "Out for Delivery",
                "customer_name": "Sarah Wilson",
                "product": "Tablet",
                "date_ordered": "2024-01-17"
            },
            {
                "order_id": "ORDER002",
                "status": "Cancelled",
                "customer_name": "David Brown",
                "product": "Smartwatch",
                "date_ordered": "2024-01-13"
            },
            {
                "order_id": "12345",
                "status": "Confirmed",
                "customer_name": "Lisa Anderson",
                "product": "Camera",
                "date_ordered": "2024-01-18"
            },
            {
                "order_id": "67890",
                "status": "Shipped",
                "customer_name": "Tom Miller",
                "product": "Gaming Console",
                "date_ordered": "2024-01-12"
            },
            {
                "order_id": "ABC123",
                "status": "Processing",
                "customer_name": "Emily Davis",
                "product": "Keyboard",
                "date_ordered": "2024-01-19"
            },
            {
                "order_id": "XYZ789",
                "status": "Delivered",
                "customer_name": "Chris Garcia",
                "product": "Mouse",
                "date_ordered": "2024-01-11"
            },
            {
                "order_id": "TEST001",
                "status": "Shipped",
                "customer_name": "Anna Martinez",
                "product": "Monitor",
                "date_ordered": "2024-01-20"
            }
        ]
        
        # Clear existing data
        collection.delete_many({})
        
        # Insert sample data
        result = collection.insert_many(sample_orders)
        
        print(f"Successfully inserted {len(result.inserted_ids)} orders into MongoDB!")
        print("\nSample orders created:")
        for order in sample_orders:
            print(f"Order ID: {order['order_id']} - Status: {order['status']}")
            
        # Test query
        print(f"\nTotal orders in database: {collection.count_documents({})}")
        
        # Close connection
        client.close()
        
    except Exception as e:
        print(f"Error setting up MongoDB: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    setup_mongodb()
