#!/usr/bin/env python3

import sys

import dotenv
from google.cloud import vision
from google.cloud.vision_v1.types.image_annotator import AnnotateImageRequest, Feature

dotenv.load_dotenv()

client = vision.ImageAnnotatorClient.from_service_account_file("credentials.json")

with open(sys.argv[1], "rb") as f:
    image_content = f.read()

response = client.annotate_image(
    AnnotateImageRequest(
        image=vision.Image(content=image_content),
        features=[Feature(type_=Feature.Type.DOCUMENT_TEXT_DETECTION)],
    )
)

if response.error.message:
    raise Exception(response.error.message)

print(response.full_text_annotation.text)
