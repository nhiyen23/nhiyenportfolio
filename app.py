"""
Portfolio Web App - Yen Nhi
Graphic Designer Intern
Deployed on Streamlit Cloud
"""

import streamlit as st

# ===== PAGE CONFIG =====
st.set_page_config(
    page_title="Yen Nhi - Graphic Designer Portfolio",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== CUSTOM CSS =====
def apply_custom_css():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700;900&family=Poppins:wght@300;400;500;600;700&display=swap');
        
        /* Hide Streamlit Elements */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        .stDeployButton {visibility: hidden;}
        
        /* Global Styles */
        .main {
            background: linear-gradient(135deg, #FFF5F7 0%, #FFF9F0 50%, #E8F5E9 100%);
        }
        
        /* Typography */
        h1, h2, h3 {
            font-family: 'Playfair Display', serif;
        }
        
        p, li, div {
            font-family: 'Poppins', sans-serif;
        }
        
        /* Hero Section */
        .hero-container {
            text-align: center;
            padding: 5rem 2rem;
            background: linear-gradient(135deg, rgba(255, 229, 229, 0.6) 0%, rgba(255, 249, 240, 0.6) 100%);
            border-radius: 30px;
            margin: 2rem 0 3rem 0;
            box-shadow: 0 20px 60px rgba(0,0,0,0.1);
            backdrop-filter: blur(10px);
        }
        
        .hero-subtitle {
            font-family: 'Poppins', sans-serif;
            font-size: 1.1rem;
            letter-spacing: 5px;
            text-transform: uppercase;
            color: #FF6B6B;
            font-weight: 600;
            margin-bottom: 1rem;
        }
        
        .hero-title {
            font-family: 'Playfair Display', serif;
            font-size: 6rem;
            font-weight: 900;
            background: linear-gradient(135deg, #FF6B6B 0%, #FFB88C 50%, #95E1D3 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 1.5rem 0;
            line-height: 1.1;
        }
        
        .hero-role {
            font-family: 'Poppins', sans-serif;
            font-size: 1.8rem;
            color: #34495E;
            font-weight: 400;
            margin: 1.5rem 0 1rem 0;
        }
        
        .hero-location {
            font-family: 'Poppins', sans-serif;
            font-size: 1.1rem;
            color: #2D3436;
            letter-spacing: 3px;
            opacity: 0.7;
        }
        
        .decorative-line {
            width: 120px;
            height: 4px;
            background: linear-gradient(90deg, #FF6B6B, #FFB88C);
            margin: 2rem auto;
            border-radius: 2px;
        }
        
        /* Section Titles */
        .section-title {
            font-family: 'Playfair Display', serif;
            font-size: 3.5rem;
            font-weight: 700;
            background: linear-gradient(135deg, #FF6B6B, #FFB88C);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 2rem 0 2rem 0;
        }
        
        /* Content Boxes */
        .content-box {
            background: white;
            padding: 3rem;
            border-radius: 20px;
            box-shadow: 0 15px 40px rgba(0,0,0,0.08);
            margin: 2rem 0;
        }
        
        .content-box-gradient {
            background: linear-gradient(135deg, #FFE5E5 0%, #FFF9F0 100%);
            padding: 3rem;
            border-radius: 20px;
            margin: 2rem 0;
            position: relative;
        }
        
        /* Text Styles */
        .body-text {
            font-family: 'Poppins', sans-serif;
            font-size: 1.1rem;
            line-height: 1.9;
            color: #34495E;
            margin: 1.2rem 0;
        }
        
        .highlight-text {
            color: #FF6B6B;
            font-weight: 600;
        }
        
        /* Skills Tags */
        .skill-tag {
            background: linear-gradient(135deg, #FFE5E5, #FFE8D6);
            padding: 0.7rem 1.5rem;
            border-radius: 25px;
            margin: 0.5rem;
            display: inline-block;
            font-family: 'Poppins', sans-serif;
            font-size: 0.95rem;
            color: #FF6B6B;
            font-weight: 500;
            border: 2px solid rgba(255, 107, 107, 0.2);
        }
        
        /* Cards */
        .experience-card {
            background: linear-gradient(135deg, #FFE5E5 0%, #FFF4E6 100%);
            padding: 2.5rem;
            border-radius: 20px;
            margin: 2rem 0;
            border-left: 6px solid #FF6B6B;
            box-shadow: 0 10px 30px rgba(0,0,0,0.08);
        }
        
        .experience-header {
            font-family: 'Poppins', sans-serif;
            font-size: 1.5rem;
            font-weight: 700;
            color: #FF6B6B;
            margin-bottom: 0.5rem;
        }
        
        .experience-role {
            font-family: 'Poppins', sans-serif;
            font-size: 1.05rem;
            color: #34495E;
            font-style: italic;
            margin-bottom: 1.5rem;
        }
        
        .project-card {
            background: white;
            padding: 3rem;
            border-radius: 20px;
            margin: 2rem 0;
            box-shadow: 0 20px 50px rgba(0,0,0,0.1);
            border-top: 5px solid;
            border-image: linear-gradient(90deg, #FF6B6B, #FFB88C, #95E1D3) 1;
        }
        
        .project-title {
            font-family: 'Playfair Display', serif;
            font-size: 2rem;
            font-weight: 700;
            color: #FF6B6B;
            margin-bottom: 1.5rem;
        }
        
        /* Lists */
        .custom-list {
            list-style: none;
            padding-left: 0;
        }
        
        .custom-list li {
            padding: 0.8rem 0;
            padding-left: 2rem;
            position: relative;
            font-size: 1.05rem;
            color: #34495E;
        }
        
        .custom-list li:before {
            content: "▸";
            position: absolute;
            left: 0;
            color: #95E1D3;
            font-size: 1.3rem;
        }
        
        /* Sidebar */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #FFE5E5 0%, #FFF9F0 100%);
        }
        
        /* Images */
        .stImage {
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }
        
        /* Responsive */
        @media (max-width: 768px) {
            .hero-title {
                font-size: 3.5rem;
            }
            .section-title {
                font-size: 2.5rem;
            }
        }
    </style>
    """, unsafe_allow_html=True)

apply_custom_css()

# ===== SIDEBAR NAVIGATION =====
with st.sidebar:
    st.markdown("""
    <div style='text-align: center; padding: 2rem 0;'>
        <h2 style='font-family: Playfair Display, serif; color: #FF6B6B; font-size: 2rem;'>🎨 Portfolio</h2>
        <p style='font-family: Poppins, sans-serif; color: #34495E; font-size: 1.2rem; font-weight: 500;'>Yen Nhi</p>
        <div style='width: 60px; height: 3px; background: linear-gradient(90deg, #FF6B6B, #FFB88C); margin: 1rem auto;'></div>
    </div>
    """, unsafe_allow_html=True)
    
    page = st.radio(
        "Navigation",
        ["🏠 Home", "👋 About Me", "🌟 Vision", "🎓 Education", "💪 Skills", "💼 Experience", "🚀 Projects"],
        label_visibility="collapsed"
    )
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("""
    <div style='text-align: center; padding: 1rem; background: rgba(255,255,255,0.5); border-radius: 10px;'>
        <p style='font-size: 0.85rem; color: #34495E; margin: 0;'>📧 Contact</p>
        <p style='font-size: 0.9rem; color: #FF6B6B; font-weight: 500; margin: 0.5rem 0;'>yennhi@email.com</p>
    </div>
    """, unsafe_allow_html=True)

# ===== HOME PAGE =====
if page == "🏠 Home":
    st.markdown("""
    <div class='hero-container'>
        <div class='hero-subtitle'>PORTFOLIO</div>
        <h1 class='hero-title'>YEN NHI</h1>
        <div class='decorative-line'></div>
        <div class='hero-role'>Graphic Designer Intern</div>
        <div class='hero-location'>Ha Noi, Vietnam</div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class='content-box' style='text-align: center; min-height: 200px;'>
            <div style='font-size: 3rem; margin-bottom: 1rem;'>🎨</div>
            <h3 style='color: #FF6B6B; font-family: Poppins, sans-serif; margin-bottom: 1rem;'>Creative</h3>
            <p class='body-text'>Passionate about visual storytelling and innovative design solutions</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='content-box' style='text-align: center; min-height: 200px;'>
            <div style='font-size: 3rem; margin-bottom: 1rem;'>📚</div>
            <h3 style='color: #FFB88C; font-family: Poppins, sans-serif; margin-bottom: 1rem;'>Learning</h3>
            <p class='body-text'>Continuously improving skills through practice and real projects</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class='content-box' style='text-align: center; min-height: 200px;'>
            <div style='font-size: 3rem; margin-bottom: 1rem;'>🤝</div>
            <h3 style='color: #95E1D3; font-family: Poppins, sans-serif; margin-bottom: 1rem;'>Collaborative</h3>
            <p class='body-text'>Strong teamwork and communication with marketing teams</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Featured work preview
    st.markdown("<h2 class='section-title' style='text-align: center;'>Featured Work</h2>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    images = [
        ("https://images.unsplash.com/photo-1561070791-2526d30994b5?w=500&h=500&fit=crop", "Design Tools"),
        ("https://images.unsplash.com/photo-1626785774573-4b799315345d?w=500&h=500&fit=crop", "Workspace"),
        ("https://images.unsplash.com/photo-1572044162444-ad60f128bdea?w=500&h=500&fit=crop", "Colors"),
        ("https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=500&h=500&fit=crop", "Typography")
    ]
    
    for col, (img_url, caption) in zip([col1, col2, col3, col4], images):
        with col:
            st.image(img_url, caption=caption, use_container_width=True)

# ===== ABOUT ME PAGE =====
elif page == "👋 About Me":
    st.markdown("<h1 class='section-title'>About Me</h1>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='content-box'>
        <p class='body-text'>
            Hello, I'm <span class='highlight-text'>Yen Nhi</span>, a passionate Graphic Design Intern candidate with a strong interest in visual communication and creative storytelling. I have hands-on experience in designing posters, banners, and digital content for student organizations and educational projects.
        </p>
        <p class='body-text'>
            With a background in Marketing and Communication activities, I understand not only how to design visually appealing products but also how to deliver messages effectively to target audiences. I enjoy transforming ideas into meaningful visuals and continuously improving my design skills through practice and real projects.
        </p>
        <p class='body-text'>
            I am currently seeking an internship opportunity where I can contribute my creativity, learn from professionals, and grow into a well-rounded graphic designer.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.image("https://images.unsplash.com/photo-1561070791-2526d30994b5?w=800&h=600&fit=crop", 
                 caption="Creative Design Tools", use_container_width=True)
    with col2:
        st.image("https://images.unsplash.com/photo-1626785774573-4b799315345d?w=800&h=600&fit=crop", 
                 caption="Inspiring Workspace", use_container_width=True)

# ===== VISION PAGE =====
elif page == "🌟 Vision":
    st.markdown("<h1 class='section-title'>Vision</h1>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='content-box-gradient'>
        <p class='body-text' style='font-size: 1.3rem; font-weight: 500; text-align: center;'>
            My vision is to become a professional graphic designer who creates impactful visual experiences that connect brands with people.
        </p>
        <div class='decorative-line'></div>
        <p class='body-text'>
            I aim to develop strong design thinking, master industry-standard tools, and continuously explore new trends in digital design. In the long term, I hope to work in creative teams where collaboration, innovation, and storytelling play key roles in building meaningful products and campaigns.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    goals = [
        ("🎯", "Design Thinking", "Develop strong conceptual and strategic design skills"),
        ("🛠️", "Master Tools", "Excel in industry-standard design software"),
        ("🚀", "Innovation", "Stay ahead with emerging design trends")
    ]
    
    for col, (icon, title, desc) in zip([col1, col2, col3], goals):
        with col:
            st.markdown(f"""
            <div class='content-box' style='text-align: center; min-height: 180px;'>
                <div style='font-size: 3rem; margin-bottom: 1rem;'>{icon}</div>
                <h3 style='color: #FF6B6B; font-family: Poppins, sans-serif;'>{title}</h3>
                <p class='body-text'>{desc}</p>
            </div>
            """, unsafe_allow_html=True)

# ===== EDUCATION PAGE =====
elif page == "🎓 Education":
    st.markdown("<h1 class='section-title'>Education</h1>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='content-box'>
        <h3 style='color: #FF6B6B; font-family: Poppins, sans-serif; font-size: 1.6rem; margin-bottom: 0.5rem;'>
            Second-year student in Economics
        </h3>
        <p style='font-family: Poppins, sans-serif; color: #34495E; font-size: 1.2rem; font-style: italic; margin-bottom: 2.5rem;'>
            Foreign Trade University (FTU)
        </p>
        
        <h4 style='color: #FFB88C; font-family: Poppins, sans-serif; font-size: 1.3rem; margin-top: 2rem; margin-bottom: 1rem;'>
            📚 Relevant Coursework:
        </h4>
        <ul class='custom-list'>
            <li>Marketing Fundamentals</li>
            <li>Digital Communication</li>
            <li>Consumer Behavior</li>
            <li>Branding Basics</li>
        </ul>
        
        <h4 style='color: #95E1D3; font-family: Poppins, sans-serif; font-size: 1.3rem; margin-top: 2.5rem; margin-bottom: 1rem;'>
            ✨ Additional Learning:
        </h4>
        <ul class='custom-list'>
            <li>Self-study Graphic Design via online courses and practice projects</li>
            <li>Experience in club media teams and event communication</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# ===== SKILLS PAGE =====
elif page == "💪 Skills":
    st.markdown("<h1 class='section-title'>Personal Skills</h1>", unsafe_allow_html=True)
    
    # Hard Skills
    st.markdown("<h3 style='color: #FF6B6B; font-family: Poppins, sans-serif; font-size: 2rem; margin-top: 2rem; margin-bottom: 1.5rem;'>💻 Hard Skills</h3>", unsafe_allow_html=True)
    
    hard_skills = [
        "Canva", "Adobe Illustrator", "Photoshop",
        "Layout Design", "Poster Design", "Banner Design",
        "Social Media Graphics", "UI/Visual Thinking",
        "Branding", "Content Visualization", "HTML/CSS"
    ]
    
    skills_html = "".join([f"<span class='skill-tag'>{skill}</span>" for skill in hard_skills])
    st.markdown(f"<div style='margin: 1.5rem 0;'>{skills_html}</div>", unsafe_allow_html=True)
    
    # Soft Skills
    st.markdown("<h3 style='color: #FFB88C; font-family: Poppins, sans-serif; font-size: 2rem; margin-top: 3rem; margin-bottom: 1.5rem;'>🌟 Soft Skills</h3>", unsafe_allow_html=True)
    
    soft_skills = [
        "Creativity", "Visual Storytelling", "Responsibility",
        "Time Management", "Deadline Awareness", "Teamwork",
        "Communication", "Adaptability", "Attention to Detail"
    ]
    
    skills_html = "".join([f"<span class='skill-tag'>{skill}</span>" for skill in soft_skills])
    st.markdown(f"<div style='margin: 1.5rem 0;'>{skills_html}</div>", unsafe_allow_html=True)
    
    # Design Showcase
    st.markdown("<h3 style='color: #95E1D3; font-family: Poppins, sans-serif; font-size: 2rem; margin-top: 3rem; margin-bottom: 1.5rem;'>🎨 Design Showcase</h3>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    showcase_images = [
        ("https://images.unsplash.com/photo-1561070791-2526d30994b5?w=500&h=500&fit=crop", "Tools"),
        ("https://images.unsplash.com/photo-1626785774573-4b799315345d?w=500&h=500&fit=crop", "Process"),
        ("https://images.unsplash.com/photo-1572044162444-ad60f128bdea?w=500&h=500&fit=crop", "Colors"),
        ("https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=500&h=500&fit=crop", "Typography")
    ]
    
    for col, (img, caption) in zip([col1, col2, col3, col4], showcase_images):
        with col:
            st.image(img, caption=caption, use_container_width=True)

# ===== EXPERIENCE PAGE =====
elif page == "💼 Experience":
    st.markdown("<h1 class='section-title'>Experience</h1>", unsafe_allow_html=True)
    
    # Experience 1
    st.markdown("""
    <div class='experience-card'>
        <div class='experience-header'>Media & Marketing Member</div>
        <div class='experience-role'>IPC Organizations | 2024 – 2025</div>
        <ul class='custom-list'>
            <li>Designed posters, banners, and social media visuals for events and campaigns</li>
            <li>Collaborated with marketing teams to develop creative concepts</li>
            <li>Supported branding activities for workshops and seminars</li>
            <li>Assisted in content planning and visual direction</li>
            <li>Delivered designs under tight deadlines while maintaining quality</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.image("https://images.unsplash.com/photo-1557838923-2985c318be48?w=600&h=400&fit=crop", 
                 caption="Event Promotion", use_container_width=True)
    with col2:
        st.image("https://images.unsplash.com/photo-1542744094-24638eff58bb?w=600&h=400&fit=crop", 
                 caption="Social Media", use_container_width=True)
    with col3:
        st.image("https://images.unsplash.com/photo-1611224885990-ab7363d1f2a8?w=600&h=400&fit=crop", 
                 caption="Marketing", use_container_width=True)
    
    # Experience 2
    st.markdown("""
    <div class='experience-card'>
        <div class='experience-header'>Teaching Assistant / Academic Support (Part-time)</div>
        <div class='experience-role'>NE Center</div>
        <ul class='custom-list'>
            <li>Designed simple learning materials and presentation slides</li>
            <li>Supported communication between teachers and students</li>
            <li>Developed visual content for educational purposes</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# ===== PROJECTS PAGE =====
elif page == "🚀 Projects":
    st.markdown("<h1 class='section-title'>Projects</h1>", unsafe_allow_html=True)
    
    # Project 1
    st.markdown("""
    <div class='project-card'>
        <div class='project-title'>Event Promotion Design – IP Day</div>
        <ul class='custom-list'>
            <li>Designed poster and digital banners for Intellectual Property Day</li>
            <li>Created visual identity aligned with event theme</li>
            <li>Produced social media posts for promotion</li>
        </ul>
        <div style='margin: 1.5rem 0;'>
            <span class='skill-tag'>Canva</span>
            <span class='skill-tag'>Illustrator</span>
        </div>
        <div style='background: linear-gradient(135deg, #FFE5E5, #E8F5E9); padding: 1rem; border-radius: 10px; border-left: 4px solid #FF6B6B; margin-top: 1rem;'>
            <p style='margin: 0; color: #34495E; font-weight: 500;'>✨ Outcome: Increased event visibility and engagement</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.image("https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=600&h=400&fit=crop", 
                 caption="IP Day Poster", use_container_width=True)
    with col2:
        st.image("https://images.unsplash.com/photo-1541701494587-cb58502866ab?w=600&h=400&fit=crop", 
                 caption="Event Banner", use_container_width=True)
    with col3:
        st.image("https://images.unsplash.com/photo-1600880292203-757bb62b4baf?w=600&h=400&fit=crop", 
                 caption="Social Posts", use_container_width=True)
    
    # Project 2
    st.markdown("""
    <div class='project-card'>
        <div class='project-title'>Educational Branding Content</div>
        <ul class='custom-list'>
            <li>Designed visuals for SAT and competency assessment preparation center</li>
            <li>Created banners, thumbnails, and achievement boards</li>
            <li>Focused on clean layouts and clear information hierarchy</li>
        </ul>
        <div style='margin: 1.5rem 0;'>
            <span class='skill-tag'>Photoshop</span>
            <span class='skill-tag'>Canva</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Project 3
    st.markdown("""
    <div class='project-card'>
        <div class='project-title'>Community Project – Glowbies</div>
        <ul class='custom-list'>
            <li>Designed branding materials for children-focused community project</li>
            <li>Created posters and fundraising visuals</li>
            <li>Supported storytelling through warm color palettes and friendly layouts</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.image("https://images.unsplash.com/photo-1587825140708-dfaf72ae4b04?w=600&h=400&fit=crop", 
                 caption="Glowbies Poster", use_container_width=True)
    with col2:
        st.image("https://images.unsplash.com/photo-1618004652321-13a63e576b80?w=600&h=400&fit=crop", 
                 caption="Branding", use_container_width=True)
    with col3:
        st.image("https://images.unsplash.com/photo-1488521787991-ed7bbaae773c?w=600&h=400&fit=crop", 
                 caption="Fundraising", use_container_width=True)

# ===== FOOTER =====
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style='text-align: center; padding: 3rem 2rem; background: linear-gradient(135deg, #2D3436, #34495E); color: white; border-radius: 20px; margin-top: 3rem;'>
    <p style='font-family: Poppins, sans-serif; font-size: 1.1rem; margin: 0;'>© 2025 Yen Nhi - Graphic Designer Portfolio</p>
    <p style='font-family: Poppins, sans-serif; margin: 0.8rem 0 0 0; opacity: 0.9;'>Designed with creativity and passion 🎨✨</p>
</div>
""", unsafe_allow_html=True)
