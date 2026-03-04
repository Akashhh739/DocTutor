document.addEventListener('DOMContentLoaded', () => {
    // UI Elements
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('pdf-upload');
    const uploadStatus = document.getElementById('upload-status');
    const startTutorBtn = document.getElementById('start-tutor-btn');
    
    const uploadSection = document.getElementById('upload-section');
    const tutorSection = document.getElementById('tutor-section');
    
    // Tutor UI
    const loadingQuestion = document.getElementById('loading-question');
    const questionText = document.getElementById('question-text');
    const answerInput = document.getElementById('student-answer');
    const submitBtn = document.getElementById('submit-answer-btn');
    const evalContainer = document.getElementById('evaluation-container');
    const scoreCircle = document.getElementById('score-circle');
    const scoreText = document.getElementById('score-text');
    const feedbackText = document.getElementById('feedback-text');
    const nextQuestionBtn = document.getElementById('next-question-btn');
    
    // State
    let currentQuestion = "";
    let currentContext = "";

    // --- Upload Handlers ---
    
    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.classList.add('dragover');
    });

    dropZone.addEventListener('dragleave', () => {
        dropZone.classList.remove('dragover');
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.classList.remove('dragover');
        if (e.dataTransfer.files.length) {
            handleFileUpload(e.dataTransfer.files[0]);
        }
    });

    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length) {
            handleFileUpload(e.target.files[0]);
        }
    });

    async function handleFileUpload(file) {
        if (file.type !== 'application/pdf') {
            setStatus('Please upload a valid PDF document.', 'error');
            return;
        }

        setStatus(`Uploading and processing ${file.name}...`, 'loading');
        
        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await fetch('/api/upload', {
                method: 'POST',
                body: formData
            });
            
            const data = await response.json();
            
            if (response.ok) {
                setStatus('Document ingested successfully! AI is ready.', 'success');
                startTutorBtn.classList.remove('hidden');
            } else {
                setStatus(`Error: ${data.detail}`, 'error');
            }
        } catch (error) {
            setStatus('Connection error. Is the server running?', 'error');
        }
    }

    function setStatus(msg, statusType) {
        uploadStatus.textContent = msg;
        uploadStatus.className = 'status-message';
        uploadStatus.classList.add(`status-${statusType}`);
    }

    // --- Tutor Flow ---

    startTutorBtn.addEventListener('click', () => {
        uploadSection.classList.add('hidden');
        tutorSection.classList.remove('hidden');
        fetchNextQuestion();
    });

    async function fetchNextQuestion() {
        // Reset UI
        evalContainer.classList.add('hidden');
        questionText.textContent = '';
        answerInput.value = '';
        answerInput.disabled = false;
        submitBtn.disabled = false;
        
        loadingQuestion.classList.remove('hidden');
        
        try {
            const response = await fetch('/api/generate_question');
            
            if (!response.ok) {
                throw new Error("Failed to generate question. Ensure LM Studio is active.");
            }
            
            const data = await response.json();
            currentQuestion = data.question;
            currentContext = data.context;
            
            loadingQuestion.classList.add('hidden');
            questionText.textContent = currentQuestion;
            answerInput.focus();
            
        } catch (error) {
            loadingQuestion.classList.add('hidden');
            questionText.textContent = "Error: " + error.message;
        }
    }

    submitBtn.addEventListener('click', async () => {
        const studentAnswer = answerInput.value.trim();
        if (!studentAnswer) return;

        // Loading state
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<span class="pulsing-dot" style="background:white;box-shadow:none;"></span> Evaluating...';
        answerInput.disabled = true;

        try {
            const response = await fetch('/api/evaluate_answer', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    question: currentQuestion,
                    student_answer: studentAnswer,
                    context: currentContext
                })
            });
            
            const data = await response.json();
            showEvaluation(data.score, data.feedback);
            
        } catch (error) {
            alert('Failed to evaluate answer. Ensure server is running.');
        } finally {
            submitBtn.innerHTML = 'Submit Answer';
        }
    });

    function showEvaluation(scoreFloat, feedback) {
        evalContainer.classList.remove('hidden');
        
        // Map 0-1 to 0-100
        const percentage = Math.round(scoreFloat * 100);
        scoreText.textContent = '0';
        
        // Animate Circle
        // Calculate offset (251.2 is max)
        const offset = 251.2 - (percentage / 100) * 251.2;
        
        // Colors based on score
        let strokeColor = 'var(--danger)';
        if (percentage >= 80) strokeColor = 'var(--success)';
        else if (percentage >= 50) strokeColor = 'var(--warning)';
        
        scoreCircle.style.stroke = strokeColor;
        
        // Trigger reflow
        void scoreCircle.offsetWidth;
        scoreCircle.style.strokeDashoffset = offset;
        
        // Animate Number
        animateValue(scoreText, 0, percentage, 1500);
        
        // Format markdown-like feedback simply
        feedbackText.innerHTML = feedback.replace(/\n/g, '<br/>');
        
        nextQuestionBtn.focus();
    }

    nextQuestionBtn.addEventListener('click', fetchNextQuestion);

    // Number animation utility
    function animateValue(obj, start, end, duration) {
        let startTimestamp = null;
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);
            obj.innerHTML = Math.floor(progress * (end - start) + start);
            if (progress < 1) {
                window.requestAnimationFrame(step);
            }
        };
        window.requestAnimationFrame(step);
    }
});
