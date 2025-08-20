from datetime import datetime
import logging

def transform(ti):
        data = ti.xcom_pull(task_ids="extract")
        transformed = {
            "timestamp": datetime.utcnow().isoformat(),
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "conditions": data["weather"][0]["description"],
        }
        logging.info(f"Transformed data: {transformed}")
        
        return transformed