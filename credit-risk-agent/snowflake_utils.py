import snowflake.connector
import os
from dotenv import load_dotenv

load_dotenv()

def get_customer_history_from_snowflake(customer_id):
    """
    Fetches structured payment history and credit score from Snowflake.
    """
    try:
        conn = snowflake.connector.connect(
            user=os.getenv("SNOWFLAKE_USER"),
            password=os.getenv("SNOWFLAKE_PASSWORD"),
            account=os.getenv("SNOWFLAKE_ACCOUNT"),
            warehouse="COMPUTE_WH",
            database="CREDIT_RISK_DB",
            schema="APPLICANT_DATA"
        )
        cursor = conn.cursor()
        
        # Example Query: Fetch summary of past loans
        # query = f"""
        # SELECT 
        #     total_loans_taken, 
        #     current_defaults, 
        #     avg_credit_score, 
        #     last_payment_status 
        # FROM customer_credit_history 
        # WHERE customer_id = '{customer_id}'
        # """
        
        cursor.execute(
            "SELECT * FROM CUSTOMER_PAYMENT_HISTORY WHERE customer_id = %s",
            (customer_id,),
        )

        result = cursor.fetchone()
        
        if result:
            return (f"Last 6 months payment history (1 represents payment due, 0 represents no due): {list(result[1:])}, ")
        else:
            return "No prior credit history found in Snowflake."
            
    except Exception as e:
        print(f"❌ Snowflake Error: {e}")
        return "Error fetching history."
    finally:
        if 'conn' in locals(): conn.close()
