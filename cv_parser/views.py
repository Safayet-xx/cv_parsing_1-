import os
import joblib
import numpy as np
from django.shortcuts import render, redirect
from django.conf import settings
from .models import CVDocument
from .forms import CVUploadForm
from .utils import extract_text_from_pdf, extract_text_from_docx, clean_text

# Load the model and label encoder
model_path = os.path.join(settings.BASE_DIR, 'cv_parser', 'models', 'cv_classifier_model.pkl')
model = joblib.load(model_path)

le_path = os.path.join(settings.BASE_DIR, 'cv_parser', 'models', 'label_encoder.pkl')
le = joblib.load(le_path)

# def upload_cv(request):
#     if request.method == 'POST':
#         form = CVUploadForm(request.POST, request.FILES)
#         if form.is_valid():
#             cv_document = form.save(commit=False)
            
#             file = request.FILES['file']
#             if file.name.endswith('.pdf'):
#                 text = extract_text_from_pdf(file)
#             elif file.name.endswith('.docx'):
#                 text = extract_text_from_docx(file)
#             else:
#                 text = file.read().decode('utf-8')
            
#             cleaned_text = clean_text(text)
#             cv_document.cleaned_text = cleaned_text

#             # Prediction
#             probabilities = model.predict_proba([cleaned_text])[0]
#             prediction_numeric = model.predict([cleaned_text])[0]
#             category_name = le.inverse_transform([prediction_numeric])[0]
#             cv_document.predicted_category = category_name
#             cv_document.confidence_score = np.max(probabilities) * 100

#             # Extract top features using model coefficients (LogisticRegression)
#             try:
#                 vectorizer = model.named_steps['tfidf']
#                 classifier = model.named_steps['clf']
#                 feature_names = vectorizer.get_feature_names_out()
#                 coefficients = classifier.coef_[prediction_numeric]

#                 top_indices = np.argsort(coefficients)[-10:][::-1]
#                 top_features = {
#                     feature_names[i]: float(coefficients[i])
#                     for i in top_indices
#                 }
#                 cv_document.top_features = top_features
#             except Exception as e:
#                 cv_document.top_features = {"error": str(e)}

#             # Stats
#             cv_document.processing_details = {
#                 'original_length': len(text),
#                 'cleaned_length': len(cleaned_text),
#                 'word_count': len(cleaned_text.split()),
#                 'processing_time': 'N/A'
#             }

#             cv_document.save()
#             return redirect('result', pk=cv_document.pk)
#     else:
#         form = CVUploadForm()
    
#     return render(request, 'cv_parser/upload.html', {'form': form})

def result(request, pk):
    cv_document = CVDocument.objects.get(pk=pk)
    return render(request, 'cv_parser/result.html', {'cv_document': cv_document})

def categories(request):
    return render(request, 'cv_parser/categories.html')

def home(request):
    return render(request, 'cv_parser/home.html')

def upload_cv(request):
    if request.method == 'POST':
        form = CVUploadForm(request.POST, request.FILES)
        if form.is_valid():
            cv_document = form.save(commit=False)

            file = request.FILES['file']
            if file.name.endswith('.pdf'):
                text = extract_text_from_pdf(file)
            elif file.name.endswith('.docx'):
                text = extract_text_from_docx(file)
            else:
                text = file.read().decode('utf-8')

            cleaned_text = clean_text(text)
            cv_document.cleaned_text = cleaned_text

            # Prediction
            probabilities = model.predict_proba([cleaned_text])[0]
            prediction_numeric = model.predict([cleaned_text])[0]
            category_name = le.inverse_transform([prediction_numeric])[0]
            cv_document.predicted_category = category_name
            cv_document.confidence_score = np.max(probabilities) * 100

            # Feature importance (try Pipeline or plain model)
            try:
                if hasattr(model, "named_steps"):  # Pipeline
                    vectorizer = model.named_steps['tfidf']
                    classifier = model.named_steps['clf']
                else:  # Not a pipeline (plain model)
                    # 👇 Make sure you import or load the vectorizer correctly if outside
                    from .models import tfidf_vectorizer  # Adjust based on your setup
                    vectorizer = tfidf_vectorizer
                    classifier = model

                feature_names = vectorizer.get_feature_names_out()
                coefficients = classifier.coef_[prediction_numeric]

                top_indices = np.argsort(coefficients)[-10:][::-1]
                top_features = {
                    feature_names[i]: float(coefficients[i])
                    for i in top_indices
                }
                cv_document.top_features = top_features
            except Exception as e:
                print("Feature extraction failed:", e)
                cv_document.top_features = {"error": str(e)}

            # ✅ This must be outside try block to always save
            cv_document.processing_details = {
                'original_length': len(text),
                'cleaned_length': len(cleaned_text),
                'word_count': len(cleaned_text.split()),
                'processing_time': 'N/A'
            }

            cv_document.save()
            return redirect('result', pk=cv_document.pk)
    else:
        form = CVUploadForm()

    return render(request, 'cv_parser/upload.html', {'form': form})
