#!/usr/bin/env python3

import html
import os
import re
import shlex
import shutil
import sqlite3
import subprocess

import dotenv
import flask
from google.cloud import vision
from google.cloud.vision_v1.types.image_annotator import AnnotateImageRequest, Feature

dotenv.load_dotenv()

assert shutil.which("scanimage"), "SANE must be installed"

google_vision_client = vision.ImageAnnotatorClient.from_service_account_file(
    "credentials.json"
)

db = sqlite3.connect("db.sqlite3")


def format_http_request_as_text():
    lines = [
        f"GET {flask.request.environ['REQUEST_URI']} {flask.request.environ['SERVER_PROTOCOL']}"
    ]
    for header, value in flask.request.headers.items():
        lines.append(f"{header}: {value}")
    return "\n".join(lines)


request_start_marker = "HWTTP REQUEST"
response_start_marker = "HWTTP RESPONSE"


def create_text_for_printer(http_request_text):
    return f"--- {request_start_marker} ---\n\n{http_request_text}\n\n--- {response_start_marker} ---"


def send_text_to_printer(text):
    subprocess.run(
        ["lp", *shlex.split(os.environ.get("LP_ARGS", "")), "-"],
        check=True,
        input=text.encode(),
    )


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


def extract_hwttp_response(page_text):
    assert "HWTTP RESPONSE" in page_text
    return re.sub(r"^.*?HWTTP RESPONSE", "", page_text, 1, re.DOTALL)


app = flask.Flask(__name__)


@app.route("/")
def index():
    send_text_to_printer(create_text_for_printer(format_http_request_as_text()))
    return "<pre>" + html.escape(format_http_request_as_text()) + "</pre>"


@app.route("/response")
def response():
    return (
        "<pre>"
        + html.escape(
            extract_hwttp_response(read_text_from_image(scan_page_to_image()))
        )
        + "</pre>"
    )


@app.route("/favicon.ico")
def favicon():
    return ("", 404)
