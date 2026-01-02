from connectors import salesforce

class SalesforceService:
    @staticmethod
    async def get_leads():
        return await salesforce.get_leads()

    @staticmethod
    async def create_lead(data):
        return await salesforce.create_lead(data)

    @staticmethod
    async def update_lead(lead_id, data):
        return await salesforce.update_lead(lead_id, data)

    @staticmethod
    async def delete_lead(lead_id):
        return await salesforce.delete_lead(lead_id)

    @staticmethod
    async def summarize_leads():
        return await salesforce.get_summary()