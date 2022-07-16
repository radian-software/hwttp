#!/usr/bin/env python3

import os
import shlex
import shutil
import ssl
import subprocess
import tempfile

import dotenv
import flask
from google.cloud import vision
from google.cloud.vision_v1.types.image_annotator import AnnotateImageRequest, Feature

dotenv.load_dotenv()

assert shutil.which("scanimage"), "SANE must be installed"

google_vision_client = vision.ImageAnnotatorClient.from_service_account_file(
    "credentials.json"
)


def format_http_request_as_text():
    lines = [
        f"GET {flask.request.environ['REQUEST_URI']} {flask.request.environ['SERVER_PROTOCOL']}"
    ]
    for header, value in flask.request.headers.items():
        lines.append(f"{header}: {value}")
    return "\n".join(lines)


def scan_page_to_image():
    return subprocess.run(
        ["scanimage", "--format=jpeg", *shlex.split(os.environ.get("SANE_ARGS", ""))],
        stdout=subprocess.PIPE,
        check=True,
    ).stdout


def read_text_from_image(image_bytes):

    response = google_vision_client.annotate_image(
        AnnotateImageRequest(
            image=vision.Image(content=image_bytes),
            features=[Feature(type_=Feature.Type.DOCUMENT_TEXT_DETECTION)],
        )
    )

    if response.error.message:
        raise Exception(response.error.message)

    return response.full_text_annotation.text


app = flask.Flask(__name__)


@app.route("/")
def index():
    return "<pre>" + format_http_request_as_text() + "</pre>"


@app.route("/favicon.ico")
def favicon():
    return ("", 404)
