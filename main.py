import os
from flask import Flask, request, render_template, jsonify
from werkzeug.utils import secure_filename

from utils.extractor    import extract_text
from utils.preprocessor import clean_text
from utils.matcher      import get_similarity_score
from utils.summarizer   import generate_summary

# ── App config ────────────────────────────────────────────────
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB

UPLOAD_FOLDER    = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'docx'}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename: str) -> bool:
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# ── Routes ────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('matchresume.html')


@app.route('/match', methods=['POST'])
def match():

    # Validate inputs
    if 'resumes' not in request.files:
        return jsonify({'error': 'No resume files uploaded.'}), 400

    job_description = request.form.get('job_description', '').strip()
    if not job_description:
        return jsonify({'error': 'Job description is required.'}), 400

    files = request.files.getlist('resumes')
    if not files or all(f.filename == '' for f in files):
        return jsonify({'error': 'No valid files selected.'}), 400

    results     = []
    saved_paths = []

    for file in files:
        if not allowed_file(file.filename):
            continue

        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        saved_paths.append(filepath)

        # Extract → clean → score → summarize
        raw_text     = extract_text(filepath)
        clean_resume = clean_text(raw_text)
        clean_jd     = clean_text(job_description)

        if not clean_resume:
            results.append({
                'filename': filename,
                'score':    0.0,
                'summary':  'Could not extract text from this file.'
            })
            continue

        score   = get_similarity_score(clean_resume, clean_jd)
        summary = generate_summary(clean_resume, job_description, score)

        results.append({
            'filename': filename,
            'score':    score,
            'summary':  summary
        })

    # Clean up temp files
    for path in saved_paths:
        try:
            os.remove(path)
        except Exception:
            pass

    if not results:
        return jsonify({'error': 'No valid PDF or DOCX files were processed.'}), 400

    # Sort best match first
    results.sort(key=lambda x: x['score'], reverse=True)

    return jsonify({'results': results})


# ─────────────────────────────────────────────────────────────

if __name__ == '__main__':
    app.run(debug=True)