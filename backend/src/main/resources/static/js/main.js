/**
 * SchemeSaathi Frontend JavaScript
 */

document.addEventListener('DOMContentLoaded', function () {
    // 1. Populate search bar when an example query badge is clicked
    const exampleBadges = document.querySelectorAll('.example-badge');
    const searchInput = document.getElementById('searchQueryInput');

    exampleBadges.forEach(badge => {
        badge.addEventListener('click', function (e) {
            e.preventDefault();
            const queryText = this.getAttribute('data-query') || this.innerText.trim();
            if (searchInput) {
                searchInput.value = queryText;
                searchInput.focus();
                // Optionally auto-submit if desired:
                // searchInput.closest('form').submit();
            }
        });
    });

    // 2. Threshold slider display sync
    const thresholdSlider = document.getElementById('thresholdSlider');
    const thresholdValueDisplay = document.getElementById('thresholdValueDisplay');

    if (thresholdSlider && thresholdValueDisplay) {
        thresholdSlider.addEventListener('input', function () {
            thresholdValueDisplay.innerText = Number(this.value).toFixed(2);
        });
    }

    // 3. Live viva preprocessing preview modal / interactive test
    const liveDemoBtn = document.getElementById('runLiveDemoBtn');
    if (liveDemoBtn) {
        liveDemoBtn.addEventListener('click', async function () {
            const demoInput = document.getElementById('demoTextInput');
            const resultBox = document.getElementById('demoResultBox');
            if (!demoInput || !demoInput.value.trim()) return;

            resultBox.innerHTML = '<div class="spinner-border spinner-border-sm text-primary"></div> Processing...';

            try {
                const text = encodeURIComponent(demoInput.value.trim());
                const res = await fetch(`http://localhost:5000/api/nlp/preprocess-demo?text=${text}`);
                if (!res.ok) throw new Error('NLP service error');
                const data = await res.json();

                resultBox.innerHTML = `
                    <div class="table-responsive mt-3">
                        <table class="table table-bordered table-sm">
                            <thead class="table-light">
                                <tr><th>NLP Stage</th><th>Output Representation</th></tr>
                            </thead>
                            <tbody>
                                <tr><td><strong>1. Raw Input</strong></td><td><code>${data.step_1_input}</code></td></tr>
                                <tr><td><strong>2. Lowercase & Cleaned</strong></td><td><code>${data.step_2_cleaned_lowercase}</code></td></tr>
                                <tr><td><strong>3. Tokenized (NLTK)</strong></td><td><code>[${data.step_3_tokenized.map(t => `'${t}'`).join(', ')}]</code></td></tr>
                                <tr><td><strong>4. Stopwords Filtered</strong></td><td><code>[${data.step_4_stopwords_removed.map(t => `'${t}'`).join(', ')}]</code></td></tr>
                                <tr><td><strong>5. Searchable Tokens</strong></td><td><span class="badge bg-success">${data.step_5_normalized_output || 'None'}</span></td></tr>
                            </tbody>
                        </table>
                    </div>
                `;
            } catch (err) {
                resultBox.innerHTML = `<div class="alert alert-warning py-2 mb-0">NLP Service is currently unreachable at http://localhost:5000. Start it using <code>cd nlp-service && python app.py</code></div>`;
            }
        });
    }
});
