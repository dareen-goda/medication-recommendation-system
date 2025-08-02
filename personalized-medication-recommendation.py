class Medication:
    def __init__(self, name, indication, recommendation, dosage, administration, side_effects, contraindications):
        self.name = name
        self.indication = indication
        self.recommendation = recommendation
        self.dosage = dosage
        self.administration = administration
        self.side_effects = side_effects
        self.contraindications = contraindications

class Patient:
    def __init__(self, demographics, medical_history, current_health_conditions, allergies, lifestyle_factors, current_medications):
        self.demographics = demographics
        self.medical_history = medical_history
        self.current_health_conditions = current_health_conditions
        self.allergies = allergies
        self.lifestyle_factors = lifestyle_factors
        self.current_medications = current_medications

class MedicationRecommendationSystem:
    def __init__(self, medications):
        self.medications = medications
    
    def recommend_medications(self, patient):
        recommended_medications = []
        for condition in patient.current_health_conditions:
            for medication in self.medications:
                if condition.lower() in medication.indication.lower() and medication.name not in patient.current_medications:
                    recommended_medications.append(medication)
        return recommended_medications

    def recommend_lifestyle_changes(self, patient):
        lifestyle_recommendations = []
        if "sedentary lifestyle" in patient.lifestyle_factors:
            lifestyle_recommendations.append("Recommend incorporating regular physical activity into daily routine, such as brisk walking or cycling, for at least 30 minutes per day.")
        if "high-stress job" in patient.lifestyle_factors:
            lifestyle_recommendations.append("Suggest stress-reduction techniques such as mindfulness meditation, deep breathing exercises, or yoga to help manage stress levels.")
        return lifestyle_recommendations

# Define medications
med1 = Medication("Ramipril", "Hypertension", "ACE Inhibitor", "5 mg once daily", "Take with or without food", "Dry cough, dizziness, hyperkalemia", "History of angioedema")
med2 = Medication("Sitagliptin", "Type 2 Diabetes", "Antidiabetic Medication", "100 mg once daily", "Take with or without food", "Hypoglycemia, upper respiratory tract infection, headache", "Severe renal impairment")

# Create recommendation system
medications = [med1, med2]
med_recommendation_system = MedicationRecommendationSystem(medications)

# Patient information
# Ask questions to gather patient information
print("Welcome to the Personalized Medication Recommendation System!")
print("Please answer the following questions to help us provide tailored recommendations.")

demographics = input("Please enter your demographics (e.g., Female, 35 years old): ")
medical_history = input("Please enter your medical history (separated by commas): ")
current_conditions = input("Please enter your current health conditions (separated by commas): ").split(",")
allergies = input("Please enter any allergies you have (separated by commas): ").split(",")
lifestyle_factors = input("Please enter your lifestyle factors (separated by commas): ").split(",")
current_medications = input("Please enter your current medications (separated by commas): ").split(",")

# Create a Patient object
patient = Patient(demographics, medical_history, current_conditions, allergies, lifestyle_factors, current_medications)

# Medication recommendations
recommended_medications = med_recommendation_system.recommend_medications(patient)
print("\nMedication Recommendations:")
for medication in recommended_medications:
    print(f"\n{medication.name} for {medication.indication}:")
    print(f"Recommendation: {medication.recommendation}")
    print(f"Dosage: {medication.dosage}")
    print(f"Administration: {medication.administration}")
    print(f"Potential Side Effects: {medication.side_effects}")
    print(f"Contraindications: {medication.contraindications}")

# Lifestyle recommendations
lifestyle_recommendations = med_recommendation_system.recommend_lifestyle_changes(patient)
print("\nLifestyle Recommendations:")
for recommendation in lifestyle_recommendations:
    print(recommendation)

