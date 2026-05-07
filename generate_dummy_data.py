import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta

# Initialize Faker
fake = Faker()

def generate_contacts(num_records=50):
    data = []
    for _ in range(num_records):
        # Generate realistic names and emails
        first_name = fake.first_name()
        last_name = fake.last_name()
        
        # Create a clean, professional-looking email
        email = f"{first_name.lower()}.{last_name.lower()}@example.com"
        
        # Generate a random future date for the reminder (1 to 30 days from now)
        future_date = datetime.now() + timedelta(days=random.randint(1, 30))
        reminder_time = future_date.strftime("%Y-%m-%d %H:%M:%S")

        # Status distribution (mostly active)
        status = random.choice(["Active", "Active", "Active", "Inactive"])

        data.append({
            "Name": f"{first_name} {last_name}",
            "Email": email,
            "ReminderTime": reminder_time,
            "Status": status
        })

    # Convert to Pandas DataFrame
    df = pd.DataFrame(data)
    
    # Save to your data folder
    output_path = "data/sample_contacts.csv"
    df.to_csv(output_path, index=False)
    print(f"✅ Successfully generated {num_records} dummy contacts at '{output_path}'")

# Run the generator
if __name__ == "__main__":
    generate_contacts(20) # Change this number to generate more or fewer rows