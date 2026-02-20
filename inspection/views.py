from django.shortcuts import render

# Create your views here.
import base64
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Inspection, InspectionResult, ParameterMaster
from .services.ai_service import generate_embedding
from .services.vector_service import search_embedding
from django.core.files.base import ContentFile
import uuid


@csrf_exempt
def upload_image(request):
    if request.method == "POST":
        import json
        data = json.loads(request.body)
        image_data = data["image"]
        parameter_id = data["parameter_id"]
        inspection_id = data["inspection_id"]

        format, imgstr = image_data.split(";base64,")
        ext = format.split("/")[-1]
        file_name = f"{uuid.uuid4()}.{ext}"

        image_file = ContentFile(base64.b64decode(imgstr), name=file_name)

        inspection = Inspection.objects.get(id=inspection_id)
        parameter = ParameterMaster.objects.get(id=parameter_id)

        result = InspectionResult.objects.create(
            inspection=inspection,
            parameter=parameter,
            captured_image=image_file,
            similarity_score=0,
            status="Processing",
            remarks=""
        )

        embedding = generate_embedding(result.captured_image.path)
        search_result = search_embedding(embedding)

        similarity_score = search_result[0].metadata.get("score", 0)

        if similarity_score >= parameter.threshold:
            status = "Good"
            remarks = "Condition acceptable"
        else:
            status = "Bad"
            remarks = "Needs attention"

        result.similarity_score = similarity_score
        result.status = status
        result.remarks = remarks
        result.save()

        return JsonResponse({"status": status, "score": similarity_score})