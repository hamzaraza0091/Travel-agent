def visa_node(state):
    return {
        "visa_info": {
            "visa_required": True,
            "type": "Tourist Visa",
            "processing_time": "3-5 days",
            "cost": "$100",
            "documents": [
                "Passport",
                "Passport Photo",
                "Bank Statement"
            ]
        }
    }