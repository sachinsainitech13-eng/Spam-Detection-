from transformers import pipeline

classifier = pipeline(
    "text-classification",
    model="mrm8488/bert-tiny-finetuned-sms-spam-detection"
)

def predict_spam(text):
    result = classifier(text)[0]

    label = "Spam" if result['label'] == 'LABEL_1' else "Not Spam"

    return {
        "prediction": label,
        "confidence": float(result['score'])
    }