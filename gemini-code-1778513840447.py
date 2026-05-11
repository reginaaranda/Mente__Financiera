import os

# Define the HTML content based on the briefing requirements
html_content = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mente Financiera | Domina tu dinero con IA</title>
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=Poppins:wght@600;700&family=Space+Mono&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --azul-profundo: #1A233A;
            --azul-light: #1E2F4A;
            --verde-cian: #0ABAB5;
            --naranja-calido: #FF6B35;
            --blanco: #FFFFFF;
            --gris-perla: #F4F6F9;
            --gris-oscuro: #4A5568;
            --shadow: 0 4px 20px rgba(0,0,0,0.05);
            --transition: all 0.3s ease;
        }

        /* Base Styles */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        html {
            scroll-behavior: smooth;
        }

        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--blanco);
            color: var(--azul-profundo);
            line-height: 1.6;
            overflow-x: hidden;
        }

        h1, h2, h3 {
            font-family: 'Poppins', sans-serif;
            font-weight: 700;
        }

        a {
            text-decoration: none;
            transition: var(--transition);
        }

        ul {
            list-style: none;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 20px;
        }

        .btn {
            display: inline-block;
            padding: 14px 32px;
            border-radius: 30px;
            font-weight: 600;
            cursor: pointer;
            border: none;
            text-align: center;
            font-family: 'Poppins', sans-serif;
            transition: var(--transition);
        }

        .btn-primary {
            background-color: var(--verde-cian);
            color: var(--azul-profundo);
        }

        .btn-primary:hover {
            background-color: var(--naranja-calido);
            color: var(--blanco);
            transform: scale(1.03);
        }

        .btn-secondary {
            border: 2px solid var(--verde-cian);
            color: var(--verde-cian);
            background: transparent;
        }

        .btn-secondary:hover {
            background: var(--verde-cian);
            color: var(--azul-profundo);
            transform: scale(1.03);
        }

        /* Navigation */
        nav {
            background-color: var(--azul-profundo);
            padding: 20px 0;
            position: sticky;
            top: 0;
            z-index: 1000;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }

        nav .container {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .logo {
            font-family: 'Poppins', sans-serif;
            font-weight: 700;
            font-size: 1.4rem;
            color: var(--blanco);
        }

        .logo span {
            color: var(--verde-cian);
        }

        .nav-links {
            display: flex;
            gap: 30px;
            align-items: center;
        }

        .nav-links a {
            color: var(--blanco);
            font-size: 0.95rem;
            font-weight: 500;
        }

        .nav-links a:hover {
            color: var(--verde-cian);
        }

        .menu-toggle {
            display: none;
            color: var(--blanco);
            font-size: 1.5rem;
            cursor: pointer;
        }

        /* Hero Section */
        .hero {
            background: linear-gradient(135deg, var(--azul-profundo) 0%, var(--azul-light) 100%);
            color: var(--blanco);
            padding: 100px 0 120px;
            text-align: center;
        }

        .hero h1 {
            font-size: clamp(2.5rem, 5vw, 3.8rem);
            margin-bottom: 20px;
            line-height: 1.1;
        }

        .hero h2 {
            font-size: 1.5rem;
            color: var(--verde-cian);
            margin-bottom: 25px;
            font-weight: 600;
        }

        .hero p {
            max-width: 700px;
            margin: 0 auto 40px;
            font-size: 1.1rem;
            opacity: 0.9;
        }

        .hero-meta {
            margin-top: 20px;
            font-size: 0.85rem;
            opacity: 0.7;
        }

        /* Problem Section */
        .problems {
            padding: 80px 0;
            background-color: var(--blanco);
        }

        .section-title {
            text-align: center;
            margin-bottom: 60px;
        }

        .grid-3 {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 30px;
        }

        .card {
            background: var(--blanco);
            padding: 40px;
            border-radius: 8px;
            box-shadow: var(--shadow);
            border-bottom: 4px solid transparent;
            transition: var(--transition);
        }

        .card:hover {
            transform: translateY(-10px);
            border-bottom: 4px solid var(--verde-cian);
        }

        .card-icon {
            font-size: 3rem;
            margin-bottom: 20px;
            display: block;
        }

        .card h3 {
            margin-bottom: 15px;
            font-size: 1.25rem;
        }

        .card p {
            color: var(--gris-oscuro);
            font-size: 0.95rem;
        }

        /* Solution Section */
        .solution {
            padding: 100px 0;
            background-color: var(--gris-perla);
            text-align: center;
        }

        .solution h3 {
            font-size: 2.2rem;
            margin-bottom: 25px;
        }

        .solution p {
            max-width: 800px;
            margin: 0 auto;
            font-size: 1.1rem;
        }

        /* The Route Preview */
        .route-preview {
            padding: 80px 0;
        }

        .timeline {
            margin-top: 50px;
        }

        .phase-step {
            display: flex;
            align-items: center;
            margin-bottom: 30px;
            background: var(--blanco);
            padding: 25px;
            border-radius: 12px;
            box-shadow: var(--shadow);
        }

        .phase-num {
            font-family: 'Poppins', sans-serif;
            font-size: 3rem;
            font-weight: 700;
            color: var(--verde-cian);
            margin-right: 30px;
            min-width: 60px;
        }

        .phase-content h4 {
            font-family: 'Poppins', sans-serif;
            font-size: 1.3rem;
            margin-bottom: 5px;
        }

        .phase-content em {
            display: block;
            margin-bottom: 10px;
            color: var(--gris-oscuro);
            font-style: italic;
        }

        /* Lead Magnet */
        .cta-box {
            background-color: var(--azul-profundo);
            color: var(--blanco);
            padding: 80px 40px;
            border-radius: 20px;
            text-align: center;
            margin: 80px 0;
        }

        .cta-box h2 {
            font-size: 2.2rem;
            margin-bottom: 20px;
        }

        .cta-box p {
            margin-bottom: 30px;
            opacity: 0.9;
        }

        .form-inline {
            display: flex;
            gap: 15px;
            justify-content: center;
            max-width: 600px;
            margin: 0 auto 20px;
        }

        .form-inline input {
            flex: 1;
            padding: 15px 25px;
            border-radius: 30px;
            border: none;
            font-family: 'Inter', sans-serif;
            font-size: 1rem;
        }

        .cta-box .btn {
            background-color: var(--naranja-calido);
            color: var(--blanco);
        }

        .cta-box .btn:hover {
            transform: scale(1.05);
            background-color: #ff8557;
        }

        /* Testimonial */
        .testimonial {
            padding: 100px 0;
            text-align: center;
        }

        .quote-icon {
            color: var(--verde-cian);
            font-size: 4rem;
            line-height: 1;
            display: block;
            margin-bottom: 20px;
        }

        blockquote {
            font-size: 1.6rem;
            font-weight: 500;
            font-style: italic;
            max-width: 900px;
            margin: 0 auto 30px;
        }

        .author {
            font-weight: 600;
        }

        /* Detailed Route Section */
        .detailed-route {
            padding: 100px 0;
            background: var(--gris-perla);
        }

        .accordion-item {
            background: var(--blanco);
            margin-bottom: 15px;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: var(--shadow);
        }

        .accordion-header {
            padding: 25px 30px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            cursor: pointer;
            background: var(--blanco);
            transition: var(--transition);
        }

        .accordion-header:hover {
            background: #fafafa;
        }

        .accordion-header h3 {
            font-size: 1.2rem;
            margin: 0;
        }

        .accordion-icon {
            font-size: 1.5rem;
            color: var(--verde-cian);
            transition: transform 0.3s ease;
        }

        .accordion-content {
            max-height: 0;
            overflow: hidden;
            transition: max-height 0.4s ease-out, padding 0.4s ease;
            padding: 0 30px;
        }

        .accordion-item.active .accordion-content {
            max-height: 1000px; /* Suficiente para el contenido */
            padding-bottom: 30px;
        }

        .accordion-item.active .accordion-icon {
            transform: rotate(45deg);
        }

        .prompt-box {
            background: var(--azul-profundo);
            color: var(--verde-cian);
            padding: 20px;
            border-radius: 8px;
            font-family: 'Space Mono', monospace;
            margin: 20px 0;
            font-size: 0.9rem;
            border-left: 4px solid var(--naranja-calido);
            overflow-x: auto;
        }

        /* Footer */
        footer {
            background-color: var(--azul-profundo);
            color: rgba(255,255,255,0.7);
            padding: 80px 0 40px;
            font-size: 0.9rem;
        }

        .footer-grid {
            display: grid;
            grid-template-columns: 2fr 1fr 1fr;
            gap: 50px;
            margin-bottom: 50px;
        }

        .footer-logo {
            color: var(--blanco);
            font-size: 1.5rem;
            margin-bottom: 20px;
            display: inline-block;
        }

        .footer-links h4 {
            color: var(--blanco);
            margin-bottom: 20px;
        }

        .footer-links li {
            margin-bottom: 10px;
        }

        .footer-links a {
            color: inherit;
        }

        .footer-links a:hover {
            color: var(--verde-cian);
        }

        .copyright {
            border-top: 1px solid rgba(255,255,255,0.1);
            padding-top: 30px;
            text-align: center;
        }

        /* Animations */
        .reveal {
            opacity: 0;
            transform: translateY(30px);
            transition: all 0.8s ease-out;
        }

        .reveal.active {
            opacity: 1;
            transform: translateY(0);
        }

        /* Responsive */
        @media (max-width: 768px) {
            .nav-links {
                display: none; /* Simplificado para el ejemplo: requiere JS */
            }
            .menu-toggle {
                display: block;
            }
            .form-inline {
                flex-direction: column;
            }
            .grid-3 {
                grid-template-columns: 1fr;
            }
            .phase-step {
                flex-direction: column;
                text-align: center;
            }
            .phase-num {
                margin-right: 0;
                margin-bottom: 15px;
            }
            .footer-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>

    <nav>
        <div class="container">
            <a href="#" class="logo">Mente<span>.</span>Financiera</a>
            <ul class="nav-links">
                <li><a href="#inicio">Inicio</a></li>
                <li><a href="#ruta">La Ruta</a></li>
                <li><a href="#blog">Blog</a></li>
                <li><a href="#recursos">Recursos</a></li>
                <li><a href="#contacto" class="btn btn-secondary" style="padding: 10px 20px;">Empieza gratis</a></li>
            </ul>
            <div class="menu-toggle">☰</div>
        </div>
    </nav>

    <header class="hero" id="inicio">
        <div class="container">
            <h1 class="reveal">Domina tu dinero con inteligencia artificial y psicología.</h1>
            <h2 class="reveal">Sin rollos, sin culpa, para estudiantes como tú.</h2>
            <p class="reveal">Mente Financiera es la ruta gratuita que Mateo —un universitario igual que tú— siguió para dejar de adivinar en qué se le iba el dinero, armar su primer fondo de viaje y usar la IA como copiloto, no como juguete.</p>
            <div class="reveal">
                <a href="#ruta-detallada" class="btn btn-primary">Empieza la ruta gratis →</a>
            </div>
            <p class="hero-meta reveal">5 fases · 15 min por semana · Resultados que se notan</p>
        </div>
    </header>

    <section class="problems">
        <div class="container">
            <div class="section-title reveal">
                <h2>¿Te suena conocido?</h2>
            </div>
            <div class="grid-3">
                <div class="card reveal">
                    <span class="card-icon">👻</span>
                    <h3>Gastos fantasma</h3>
                    <p>Llega fin de mes y no sabes exactamente cuánto se fue en suscripciones, Uber Eats y salidas.</p>
                </div>
                <div class="card reveal">
                    <span class="card-icon">📚</span>
                    <h3>Mucha info, poca acción</h3>
                    <p>Saturado de videos sobre portafolios millonarios, pero nadie te explica cómo decidir con lo que ganas hoy.</p>
                </div>
                <div class="card reveal">
                    <span class="card-icon">🤖</span>
                    <h3>IA sin brújula</h3>
                    <p>Usas ChatGPT para los estudios, pero no te atreves a pedirle que te ayude con tu dinero de forma segura.</p>
                </div>
            </div>
        </div>
    </section>

    <section class="solution reveal">
        <div class="container">
            <h3>No necesitas ganar más. Necesitas un sistema que piense contigo.</h3>
            <p>Mente Financiera une tres disciplinas: educación financiera práctica, psicología del dinero y el poder de la IA bien usada. Todo en un solo camino, pensado para tu edad y tus sueños reales.</p>
        </div>
    </section>

    <section class="route-preview" id="ruta">
        <div class="container">
            <div class="section-title reveal">
                <h2>La Ruta de las 5 Fases</h2>
            </div>
            <div class="timeline">
                <div class="phase-step reveal">
                    <div class="phase-num">1</div>
                    <div class="phase-content">
                        <h4>Radiografía sin culpa</h4>
                        <em>"¿A dónde se fue mi dinero?"</em>
                        <p>Aprende a mapear tus gastos sin juzgarte usando un prompt de 3 líneas.</p>
                    </div>
                </div>
                <div class="phase-step reveal">
                    <div class="phase-num">2</div>
                    <div class="phase-content">
                        <h4>¿Ahorrar o invertir?</h4>
                        <em>"Calculando el viaje de mis sueños"</em>
                        <p>Mateo descubrió que su viaje era posible simulando escenarios con IA.</p>
                    </div>
                </div>
                <div class="phase-step reveal">
                    <div class="phase-num">3</div>
                    <div class="phase-content">
                        <h4>Decisiones sin meter la pata</h4>
                        <em>"Entendiendo la letra chiquita"</em>
                        <p>Aprende a leer contratos de tarjetas y créditos usando visión de IA.</p>
                    </div>
                </div>
                <div class="phase-step reveal">
                    <div class="phase-num">4</div>
                    <div class="phase-content">
                        <h4>Primeros pasos de inversión</h4>
                        <em>"Cetes vs Cripto"</em>
                        <p>Descubre por qué para tu meta actual es mejor la seguridad que el hype.</p>
                    </div>
                </div>
                <div class="phase-step reveal">
                    <div class="phase-num">5</div>
                    <div class="phase-content">
                        <h4>Tu segundo cerebro financiero</h4>
                        <em>"Sistema automático en 15 min"</em>
                        <p>Monta un tablero de control que trabaje por ti sin exponer datos reales.</p>
                    </div>
                </div>
            </div>
            <div style="text-align: center; margin-top: 40px;" class="reveal">
                <a href="#ruta-detallada" class="btn btn-primary">Ver la ruta detallada ↓</a>
            </div>
        </div>
    </section>

    <section class="testimonial reveal">
        <div class="container">
            <span class="quote-icon">“</span>
            <blockquote>
                Antes veía mis gastos y me estresaba. Ahora sé cuánto destino a cada cosa, estoy ahorrando para mi viaje a Tailandia sin fallar y hasta le explico a mis amigos cómo usar ChatGPT para no endeudarse.
            </blockquote>
            <p class="author">Mateo, 20 años, Estudiante Universitario</p>
        </div>
    </section>

    <section class="detailed-route" id="ruta-detallada">
        <div class="container">
            <div class="section-title reveal">
                <h2>Ruta de Aprendizaje Detallada</h2>
                <p>Cada fase combina una lección financiera, un sesgo psicológico y un prompt práctico.</p>
            </div>

            <div class="accordion">
                <div class="accordion-item reveal">
                    <div class="accordion-header">
                        <h3>Fase 1: Radiografía sin culpa</h3>
                        <span class="accordion-icon">+</span>
                    </div>
                    <div class="accordion-content">
                        <p><strong>Objetivo:</strong> Saber exactamente en qué gastas sin sentir culpa ni ansiedad.</p>
                        <p>En esta fase, Mateo anotó sus gastos de la última semana. En lugar de usar una app compleja, pegó la lista en la IA para categorizarlos automáticamente.</p>
                        <div class="prompt-box">
                            Actúa como un asistente financiero amigable. Voy a pasarte una lista de mis gastos de la semana. Por favor, clasifícalos en: 'Supervivencia', 'Disfrute' e 'Inversión en mí'. Identifica 2 'gastos fantasma' que podría reducir sin afectar mi felicidad.
                        </div>
                        <p><strong>Psicología aplicada:</strong> Venceremos la "Contabilidad Mental" (por qué gastamos distinto el dinero que ganamos vs el que nos regalan).</p>
                        <a href="#registro" class="btn btn-secondary" style="margin-top:20px">Descargar Guía PDF</a>
                    </div>
                </div>

                <div class="accordion-item reveal">
                    <div class="accordion-header">
                        <h3>Fase 2: ¿Ahorrar o invertir?</h3>
                        <span class="accordion-icon">+</span>
                    </div>
                    <div class="accordion-content">
                        <p><strong>Objetivo:</strong> Definir metas claras y realistas con ayuda de modelos matemáticos simples.</p>
                        <p>Mateo quería viajar, pero no sabía cuánto necesitaba ahorrar mensualmente. Usamos la IA para simular cuánto tiempo tardaría según distintos niveles de ahorro.</p>
                        <div class="prompt-box">
                            Ayúdame a planear una meta. Quiero juntar $15,000 MXN en 10 meses. Mi ingreso es de $8,000 y mis gastos fijos son de $5,000. Crea un plan de ahorro mensual y dime qué pasaría si logro ahorrar $500 extra cada mes.
                        </div>
                        <p><strong>Psicología aplicada:</strong> Sesgo del presente vs. Gratificación postergada.</p>
                    </div>
                </div>

                <div class="accordion-item reveal">
                    <div class="accordion-header">
                        <h3>Fase 3: Decisiones sin meter la pata</h3>
                        <span class="accordion-icon">+</span>
                    </div>
                    <div class="accordion-content">
                        <p><strong>Objetivo:</strong> No dejarte engañar por bancos o créditos universitarios.</p>
                        <div class="prompt-box">
                            Analiza este texto de términos y condiciones de una tarjeta de crédito. Explícame como si tuviera 15 años qué es el CAT, cuánto pagaré de anualidad y qué pasa si solo pago el mínimo.
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <section class="container" id="registro">
        <div class="cta-box reveal">
            <h2>¿Quieres montar tu propio sistema en 30 minutos?</h2>
            <p>Descarga gratis el Kit del Segundo Cerebro Financiero que Mateo usa cada semana. Incluye las 5 plantillas y el Prompt Maestro.</p>
            <form class="form-inline" id="leadForm">
                <input type="email" placeholder="Tu mejor correo..." required>
                <button type="submit" class="btn">Descargar kit gratis →</button>
            </form>
            <p id="formResponse" style="margin-top: 15px; font-weight: 500; color: var(--verde-cian); display: none;"></p>
            <p style="font-size: 0.8rem; opacity: 0.7;">Sin spam. Solo contenido que suma.</p>
        </div>
    </section>

    <footer>
        <div class="container">
            <div class="footer-grid">
                <div>
                    <a href="#" class="footer-logo">Mente<span>.</span>Financiera</a>
                    <p>Educación financiera con ética, psicología e IA para la nueva generación de profesionales en México y Latam.</p>
                </div>
                <div class="footer-links">
                    <h4>Navegación</h4>
                    <ul>
                        <li><a href="#inicio">Inicio</a></li>
                        <li><a href="#ruta">La Ruta</a></li>
                        <li><a href="#blog">Blog</a></li>
                        <li><a href="#recursos">Recursos</a></li>
                    </ul>
                </div>
                <div class="footer-links">
                    <h4>Legal & Contacto</h4>
                    <ul>
                        <li><a href="#">Privacidad</a></li>
                        <li><a href="#">Términos</a></li>
                        <li><a href="#">Sobre el proyecto</a></li>
                        <li><a href="#">Instagram / TikTok</a></li>
                    </ul>
                </div>
            </div>
            <div class="copyright">
                © 2025 Mente Financiera · Hecho con ❤️ para universitarios.
            </div>
        </div>
    </footer>

    <script>
        // Reveal elements on scroll
        const revealElements = document.querySelectorAll('.reveal');
        const revealObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('active');
                }
            });
        }, { threshold: 0.1 });

        revealElements.forEach(el => revealObserver.observe(el));

        // Accordion Logic
        const accordionHeaders = document.querySelectorAll('.accordion-header');
        accordionHeaders.forEach(header => {
            header.addEventListener('click', () => {
                const item = header.parentElement;
                const isActive = item.classList.contains('active');
                
                // Close all others
                document.querySelectorAll('.accordion-item').forEach(i => i.classList.remove('active'));
                
                if (!isActive) {
                    item.classList.add('active');
                }
            });
        });

        // Mobile Menu Toggle
        const menuToggle = document.querySelector('.menu-toggle');
        const navLinks = document.querySelector('.nav-links');
        menuToggle.addEventListener('click', () => {
            navLinks.style.display = navLinks.style.display === 'flex' ? 'none' : 'flex';
            if(navLinks.style.display === 'flex') {
                navLinks.style.flexDirection = 'column';
                navLinks.style.position = 'absolute';
                navLinks.style.top = '70px';
                navLinks.style.left = '0';
                navLinks.style.width = '100%';
                navLinks.style.backgroundColor = '#1A233A';
                navLinks.style.padding = '20px';
            }
        });

        // Fake Form Submission
        const leadForm = document.getElementById('leadForm');
        const formResponse = document.getElementById('formResponse');
        leadForm.addEventListener('submit', (e) => {
            e.preventDefault();
            leadForm.style.opacity = '0.5';
            setTimeout(() => {
                leadForm.style.display = 'none';
                formResponse.textContent = "¡Éxito! Revisa tu correo, el kit va en camino 🚀";
                formResponse.style.display = 'block';
            }, 1000);
        });
    </script>
</body>
</html>
"""

# Save the content to index.html
with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("index.html generado exitosamente.")