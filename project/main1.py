import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go

# ========== 数据库核心功能（新增） ==========
import sqlite3
import bcrypt

def init_db():
    """初始化数据库，创建用户表"""
    conn = sqlite3.connect('image_processing_platform.db')
    c = conn.cursor()
    # 创建用户表（包含角色字段）
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL,
            create_time TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def add_user(username, password, role):
    """添加新用户（密码哈希存储）"""
    try:
        conn = sqlite3.connect('image_processing_platform.db')
        c = conn.cursor()
        # 密码哈希处理（加盐）
        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)
        create_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        c.execute(
            "INSERT INTO users (username, password, role, create_time) VALUES (?, ?, ?, ?)",
            (username, hashed_password.decode('utf-8'), role, create_time)
        )
        conn.commit()
        conn.close()
        return True, "注册成功！"
    except sqlite3.IntegrityError:
        return False, "用户名已存在！"
    except Exception as e:
        return False, f"注册失败：{str(e)}"

def verify_user(username, password):
    """验证用户登录（匹配哈希密码）"""
    try:
        conn = sqlite3.connect('image_processing_platform.db')
        c = conn.cursor()
        c.execute("SELECT password, role FROM users WHERE username = ?", (username,))
        result = c.fetchone()
        conn.close()
        if result:
            hashed_password, role = result
            # 验证密码
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8')):
                return True, role  # 登录成功，返回角色
        return False, None  # 用户名或密码错误
    except Exception as e:
        st.error(f"登录验证失败：{str(e)}")
        return False, None

# 初始化数据库（首次运行自动创建）
init_db()


# 页面配置
st.set_page_config(
    page_title="融思政 - 数字图像处理实验平台",
    page_icon="🇨🇳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 现代化米色思政主题CSS
def apply_modern_css():
    st.markdown("""
    <style>
    
        /* 登录页标题样式（新增） */
    .login-header {
        font-size: 2rem; /* 原2.5rem → 缩小字体 */
        color: var(--primary-red);
        text-align: center;
        margin-bottom: 1.5rem; /* 原2rem → 缩小底部间距 */
        font-weight: bold;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        background: linear-gradient(135deg, var(--primary-red), var(--dark-red));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .login-form-container {
        margin-bottom: 12px; /* 缩小表单项之间的间距 */
    }
    /* 登录表单标签样式（新增） */
    .login-form-label {
        font-size: 14px;
        color: var(--dark-text);
        text-align: left;
        margin-bottom: 4px;
        display: block;
    }

    /* 登录卡片样式（新增） */
    .login-card {
        background: linear-gradient(135deg, #fff9f9, #fff0f0);
        padding: 35px;
        border-radius: 20px;
        border: 3px solid var(--primary-red);
        margin: 20px auto;
        box-shadow: 0 8px 16px rgba(220, 38, 38, 0.2);
        max-width: 500px;
        text-align: center;
    }

    /* 成功/错误消息样式（新增） */
    .success-msg {
        background: linear-gradient(135deg, #d4edda, #c3e6cb);
        border: 2px solid #28a745;
        border-radius: 10px;
        padding: 15px;
        margin: 15px 0;
        color: #155724;
        font-weight: 500;
    }

    .error-msg {
        background: linear-gradient(135deg, #f8d7da, #f5c6c6);
        border: 2px solid #dc3545;
        border-radius: 10px;
        padding: 15px;
        margin: 15px 0;
        color: #721c24;
        font-weight: 500;
    }

    /* 登录/注册按钮特殊样式（新增） */
    .auth-btn {
        background: linear-gradient(135deg, var(--primary-red), #8b0000) !important;
        font-size: 18px !important;
        padding: 15px !important;
    }

    /* 切换按钮样式（新增） */
    .switch-btn {
        background: linear-gradient(135deg, #f8f9fa, #e9ecef) !important;
        color: var(--dark-red) !important;
        font-size: 14px !important;
        padding: 8px !important;
    }

    /* 输入框样式（登录页专用，新增） */
    .stTextInput>div>div>input, .stPasswordInput>div>div>input {
        border: 2px solid var(--primary-red);
        border-radius: 8px;
        padding: 12px;
        font-size: 16px;
    }

    /* 角色标签样式（新增） */
    .role-tag {
        background: var(--gold);
        color: var(--dark-red);
        padding: 5px 12px;
        border-radius: 20px;
        font-weight: bold;
        font-size: 14px;
        display: inline-block;
        margin-top: 10px;
    }
    /* 现代化米色主题变量 */
    :root {
        --primary-red: #dc2626;
        --dark-red: #b91c1c;
        --accent-red: #ef4444;
        --light-red: #fee2e2;
        --beige-light: #fefaf0;
        --beige-medium: #fdf6e3;
        --beige-dark: #faf0d9;
        --gold: #d4af37;
        --light-gold: #fef3c7;
        --dark-text: #1f2937;
        --light-text: #6b7280;
        --card-shadow: 0 10px 25px -5px rgba(220, 38, 38, 0.1), 0 8px 10px -6px rgba(220, 38, 38, 0.1);
        --hover-shadow: 0 25px 50px -12px rgba(220, 38, 38, 0.25);
    }
    
    /* 整体页面背景 - 米色渐变 */
    .stApp {
        background: linear-gradient(135deg, #fefaf0 0%, #fdf6e3 50%, #faf0d9 100%);
    }
    
    /* 主容器 */
    .main-container {
        background: linear-gradient(135deg, #fefaf0 0%, #fdf6e3 50%, #faf0d9 100%);
        min-height: 100vh;
    }
    
    /* 现代化头部 */
    .modern-header {
        background: linear-gradient(135deg, var(--primary-red) 0%, var(--dark-red) 100%);
        color: white;
        padding: 40px;
        text-align: center;
        border-radius: 24px;
        margin: 20px 0 40px 0;
        box-shadow: var(--card-shadow);
        position: relative;
        overflow: hidden;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .modern-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 100" fill="%23ffffff" opacity="0.1"><polygon points="0,0 1000,50 1000,100 0,100"/></svg>');
        background-size: cover;
    }
    
    .main-title {
        font-size: 3rem;
        margin-bottom: 15px;
        font-weight: 800;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        position: relative;
        background: linear-gradient(135deg, #fff, #fef3c7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
    }
    
    .subtitle {
        font-size: 1.3rem;
        opacity: 0.95;
        line-height: 1.6;
        max-width: 800px;
        margin: 0 auto;
        font-weight: 300;
        position: relative;
        text-align: center;
    }
    
    /* 动态LOGO容器 */
    .logo-container {
        display: flex;
        justify-content: center;
        align-items: center;
        margin: 20px 0;
    }
    
    .dynamic-logo {
        width: 200px;
        height: 200px;
        animation: logoFloat 3s ease-in-out infinite;
    }
    
    @keyframes logoFloat {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }
    
    /* 现代化导航卡片 */
    .modern-nav-card {
        background: white;
        border-radius: 20px;
        padding: 40px 30px;
        box-shadow: var(--card-shadow);
        text-align: center;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        cursor: pointer;
        border: 2px solid transparent;
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        position: relative;
        overflow: hidden;
    }
    
    .modern-nav-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(220, 38, 38, 0.1), transparent);
        transition: left 0.6s;
    }
    
    .modern-nav-card:hover::before {
        left: 100%;
    }
    
    .modern-nav-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: var(--hover-shadow);
        border-color: var(--primary-red);
    }
    
    .modern-nav-card.lab {
        background: linear-gradient(135deg, #fff, var(--beige-light));
        border-top: 4px solid var(--primary-red);
    }
    
    .modern-nav-card.resources {
        background: linear-gradient(135deg, #fff, var(--beige-light));
        border-top: 4px solid var(--accent-red);
    }
    
    .modern-nav-card.footprint {
        background: linear-gradient(135deg, #fff, var(--beige-light));
        border-top: 4px solid var(--gold);
    }
    
    .modern-nav-card.achievement {
        background: linear-gradient(135deg, #fff, var(--beige-light));
        border-top: 4px solid var(--dark-red);
    }
    
    .nav-icon {
        font-size: 4.5rem;
        margin-bottom: 25px;
        filter: drop-shadow(2px 2px 4px rgba(0,0,0,0.1));
    }
    
    .modern-nav-card h3 {
        font-size: 1.8rem;
        margin-bottom: 15px;
        font-weight: 700;
        color: var(--dark-text);
    }
    
    .modern-nav-card p {
        color: var(--light-text);
        line-height: 1.6;
        font-size: 1.1rem;
        font-weight: 400;
    }
    
    /* 现代化思政资源区 */
    .modern-gallery {
        background: white;
        border-radius: 24px;
        padding: 50px 40px;
        box-shadow: var(--card-shadow);
        margin-top: 50px;
        border: 1px solid #e5e7eb;
    }
    
    .gallery-title {
        color: var(--primary-red);
        font-size: 2.4rem;
        margin-bottom: 40px;
        text-align: center;
        font-weight: 700;
        position: relative;
        padding-bottom: 20px;
    }
    
    .gallery-title::after {
        content: '';
        position: absolute;
        bottom: 0;
        left: 50%;
        transform: translateX(-50%);
        width: 100px;
        height: 4px;
        background: linear-gradient(90deg, var(--primary-red), var(--gold));
        border-radius: 2px;
    }
    
    /* 现代化引用卡片 */
    .modern-quote {
        background: linear-gradient(135deg, var(--beige-light), #fff);
        padding: 40px;
        border-radius: 20px;
        border-left: 6px solid var(--primary-red);
        box-shadow: 0 8px 25px rgba(220, 38, 38, 0.1);
        margin-bottom: 40px;
        position: relative;
    }
    
    .modern-quote::before {
        content: '"';
        position: absolute;
        top: 20px;
        left: 30px;
        font-size: 4rem;
        color: var(--primary-red);
        opacity: 0.2;
        font-family: serif;
    }
    
    .quote-text {
        font-size: 1.5rem;
        font-style: italic;
        line-height: 1.8;
        margin-bottom: 25px;
        color: var(--dark-text);
        text-align: left;
        font-weight: 400;
        font-family: SimSun, serif;
    }
    
    .quote-author {
        text-align: left;
        color: var(--primary-red);
        font-weight: 600;
        font-size: 1.2rem;
        font-family: SimSun, serif;
    }
    
    /* 现代化科学家卡片网格 */
    .modern-scientists-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 30px;
        margin-top: 30px;
    }
    
    .modern-scientist-card {
        display: flex;
        align-items: center;
        gap: 25px;
        padding: 30px;
        background: linear-gradient(135deg, var(--beige-light), #fff);
        border-radius: 18px;
        transition: all 0.3s ease;
        border: 2px solid #e5e7eb;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
    }
    
    .modern-scientist-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(220, 38, 38, 0.15);
        border-color: var(--primary-red);
    }
    
    .modern-scientist-avatar {
        width: 90px;
        height: 90px;
        border-radius: 50%;
        background: linear-gradient(135deg, var(--primary-red), var(--dark-red));
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 2rem;
        font-weight: bold;
        box-shadow: 0 8px 20px rgba(220, 38, 38, 0.3);
        flex-shrink: 0;
        position: relative;
        overflow: hidden;
    }
    
    .modern-scientist-avatar::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(45deg, transparent, rgba(255,255,255,0.3), transparent);
        transform: rotate(45deg);
        transition: all 0.6s;
    }
    
    .modern-scientist-card:hover .modern-scientist-avatar::before {
        left: 100%;
    }
    
    .modern-scientist-info h4 {
        color: var(--primary-red);
        margin-bottom: 12px;
        font-size: 1.4rem;
        font-weight: 700;
        font-family: SimSun, serif;
    }
    
    .modern-scientist-desc {
        color: var(--light-text);
        font-size: 1rem;
        margin-bottom: 12px;
        font-weight: 500;
        font-family: SimSun, serif;
    }
    
    .modern-achievement-badge {
        background: linear-gradient(135deg, var(--primary-red), var(--accent-red));
        color: white;
        padding: 10px 20px;
        border-radius: 25px;
        font-size: 0.9rem;
        display: inline-block;
        box-shadow: 0 4px 12px rgba(239, 68, 68, 0.3);
        font-weight: 600;
        letter-spacing: 0.5px;
    }
    
    /* 现代化按钮 - 红白渐变悬浮效果 */
    .stButton button {
        background: linear-gradient(135deg, #ffffff, #fef2f2);
        color: #dc2626;
        border: 2px solid #dc2626;
        padding: 14px 28px;
        border-radius: 50px;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(220, 38, 38, 0.2);
        transition: all 0.3s ease;
        font-size: 1rem;
        letter-spacing: 0.5px;
        position: relative;
        overflow: hidden;
    }
    
    .stButton button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(220, 38, 38, 0.1), transparent);
        transition: left 0.6s;
    }
    
    .stButton button:hover {
        background: linear-gradient(135deg, #dc2626, #b91c1c);
        color: white;
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(220, 38, 38, 0.4);
        border-color: #dc2626;
    }
    
    .stButton button:hover::before {
        left: 100%;
    }
    
    /* 特殊按钮样式 - 金色边框 */
    .stButton button.gold-btn {
        border: 2px solid #d4af37;
        color: #d4af37;
        background: linear-gradient(135deg, #fffdf6, #fefaf0);
    }
    
    .stButton button.gold-btn:hover {
        background: linear-gradient(135deg, #d4af37, #b8941f);
        color: white;
        border-color: #d4af37;
    }
    
    /* 整体页面内容区域 */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        background: linear-gradient(135deg, #fefaf0 0%, #fdf6e3 50%, #faf0d9 100%);
    }
    
    /* 侧边栏样式 - 米色渐变 */
    section[data-testid="stSidebar"] {
        background: linear-gradient(135deg, #fdf6e3 0%, #faf0d9 50%, #f5e6c8 100%) !important;
    }
    
    .css-1d391kg {
        background: linear-gradient(135deg, #fdf6e3 0%, #faf0d9 50%, #f5e6c8 100%) !important;
    }
    
    /* 侧边栏内容容器 */
    .css-1lcbmhc {
        background: transparent !important;
    }
    
    /* 响应式设计 */
    @media (max-width: 768px) {
        .modern-scientists-grid {
            grid-template-columns: 1fr;
        }
        .main-title {
            font-size: 2.2rem;
        }
        .subtitle {
            font-size: 1.1rem;
        }
        .modern-nav-card {
            padding: 30px 20px;
        }
        .dynamic-logo {
            width: 150px;
            height: 150px;
        }
    }
    </style>
    """, unsafe_allow_html=True)

def create_activity_chart():
    """创建学习活动图表"""
    days = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
    activity = [4, 3, 5, 6, 4, 7, 5]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=days,
        y=activity,
        mode='lines+markers',
        name='学习活跃度',
        line=dict(color='#dc2626', width=4),
        marker=dict(size=8, color='#dc2626')
    ))
    
    fig.update_layout(
        title="本周学习活跃度",
        xaxis_title="日期",
        yaxis_title="活跃度",
        template="plotly_white",
        height=300,
        font=dict(family="Arial, sans-serif")
    )
    
    return fig

def create_dynamic_logo():
    """创建动态思政LOGO - 使用HTML组件确保动画运行"""
    logo_html = """
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <title>思政主题红金动态LOGO</title>
        <style>
            body {
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                background: transparent;
                margin: 0;
                padding: 0;
            }
            .logo-container {
                width: 200px;
                height: 200px;
                position: relative;
                animation: float 3s ease-in-out infinite;
            }
            @keyframes float {
                0%, 100% { transform: translateY(0px); }
                50% { transform: translateY(-10px); }
            }
        </style>
    </head>
    <body>
        <svg class="logo-container" viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
            <!-- 外圈：红金渐变+动态光晕 -->
            <circle cx="200" cy="200" r="180" fill="none" 
                    stroke="url(#ring-gradient)" stroke-width="15" />
            <defs>
                <linearGradient id="ring-gradient" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#e50000" />
                    <stop offset="100%" stop-color="#d4af37" />
                </linearGradient>
                
                <linearGradient id="dot-gradient" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#d4af37" />
                    <stop offset="100%" stop-color="#e50000" />
                </linearGradient>

                <!-- 光晕滤镜 -->
                <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
                    <feGaussianBlur stdDeviation="3" result="blur" />
                    <feComposite in="SourceGraphic" in2="blur" operator="over" />
                </filter>
            </defs>

            <!-- 核心元素：红金主体+呼吸动画 -->
            <g id="ideology-core" filter="url(#glow)">
                <!-- 红色主形（思政底色） -->
                <path d="M150,210 L250,210 L250,290 L200,290 L200,330 L150,330 Z" 
                      fill="#e50000" />
                <!-- 金色党徽元素（强化标识） -->
                <path d="M180,190 L200,170 L220,190 L200,210 Z" 
                      fill="#d4af37" stroke="#e50000" stroke-width="2" />
                <path d="M200,170 C215,160 230,180 230,200" 
                      stroke="#d4af37" stroke-width="4" fill="none" />
            </g>

            <!-- 引领线：金色+旋转+端点闪烁 -->
            <g id="guide-lines">
                <line x1="200" y1="200" x2="200" y2="110" 
                      stroke="#d4af37" stroke-width="4" stroke-linecap="round" />
                <line x1="200" y1="200" x2="290" y2="290" 
                      stroke="#d4af37" stroke-width="4" stroke-linecap="round" />
                <line x1="200" y1="200" x2="110" y2="290" 
                      stroke="#d4af37" stroke-width="4" stroke-linecap="round" />
                <!-- 端点（红金渐变+闪烁） -->
                <circle class="dot" cx="200" cy="110" r="10" 
                        fill="url(#dot-gradient)" stroke="#d4af37" stroke-width="2" />
                <circle class="dot" cx="290" cy="290" r="10" 
                        fill="url(#dot-gradient)" stroke="#d4af37" stroke-width="2" />
                <circle class="dot" cx="110" cy="290" r="10" 
                        fill="url(#dot-gradient)" stroke="#d4af37" stroke-width="2" />
            </g>
        </svg>

        <script>
            const guideLines = document.getElementById('guide-lines');
            const core = document.getElementById('ideology-core');
            const dots = document.querySelectorAll('.dot');
            let deg = 0;
            let scale = 1;
            let scaleDir = 0.002;
            let dotOpacity = 1;
            let dotDir = -0.01;

            // 多动画同步
            function animate() {
                // 引领线旋转
                deg += 0.08;
                guideLines.setAttribute('transform', `rotate(${deg} 200 200)`);

                // 核心元素呼吸
                scale += scaleDir;
                if (scale >= 1.05 || scale <= 0.95) scaleDir *= -1;
                core.setAttribute('transform', `scale(${scale})`);

                // 端点闪烁
                dotOpacity += dotDir;
                if (dotOpacity >= 1 || dotOpacity <= 0.6) dotDir *= -1;
                dots.forEach(dot => dot.setAttribute('opacity', dotOpacity));

                requestAnimationFrame(animate);
            }
            animate();
        </script>
    </body>
    </html>
    """
    
    # 使用components.v1.html来嵌入完整的HTML文件
    st.components.v1.html(logo_html, height=250)

def render_sidebar():
    """渲染侧边栏"""
    with st.sidebar:
        # 登录用户信息（新增）
        if st.session_state.get('logged_in', False):
            st.markdown("""
            <div style='background: linear-gradient(135deg, var(--primary-red), var(--dark-red)); color: white; 
                        padding: 20px; border-radius: 15px; text-align: center; margin-bottom: 25px;
                        box-shadow: 0 6px 12px rgba(220, 38, 38, 0.3);'>
                <h4 style='margin: 0;'>👤 欢迎回来</h4>
                <p style='margin: 10px 0 5px 0; font-size: 1.1rem; font-weight: bold;'>{}</p>
                <span class='role-tag'>{}</span>
            </div>
            """.format(st.session_state.username, st.session_state.role), unsafe_allow_html=True)

            # 退出登录按钮
            if st.button("🚪 退出登录", use_container_width=True, key="logout_btn"):
                # 清除登录状态
                st.session_state.logged_in = False
                st.session_state.username = ""
                st.session_state.role = ""
                st.rerun()

        create_dynamic_logo()
        st.markdown("""
        <div style='background: linear-gradient(135deg, #dc2626, #b91c1c); color: white; 
            padding: 25px; border-radius: 15px; text-align: center; margin-bottom: 25px;
            box-shadow: 0 6px 12px rgba(220, 38, 38, 0.3);'>
            <h3 style='margin: 0;'>🇨🇳 思政引领</h3>
            <p style='margin: 10px 0 0 0; font-size: 1rem;'>科技报国 · 创新发展</p>
        </div>
        """, unsafe_allow_html=True)
        
        # 快速导航
        st.markdown("### 🧭 快速导航")
        
        # 修复导航按钮 - 使用正确的页面路径
        if st.button("🏠 返回首页", use_container_width=True):
            st.switch_page("main.py")
        if st.button("🔬 图像处理实验室", use_container_width=True):
            st.switch_page("pages/1_🔬_图像处理实验室.py")
        if st.button("📚 学习资源中心", use_container_width=True):
            st.switch_page("pages/2_📚_学习资源中心.py")
        if st.button("📝 我的思政足迹", use_container_width=True):
            st.switch_page("pages/3_📝_我的思政足迹.py")
        if st.button("🏆 成果展示", use_container_width=True):
            st.switch_page("pages/4_🏆_成果展示.py")
        
        # 平台特色
        st.markdown("""
        <div style='background: linear-gradient(135deg, #fee2e2, #fecaca); padding: 25px; 
                    border-radius: 15px; border-left: 5px solid #dc2626; margin-bottom: 20px;
                    box-shadow: 0 4px 15px rgba(220, 38, 38, 0.2);'>
            <h4 style='color: #dc2626;'>🎯 平台特色</h4>
            <ul style='padding-left: 20px; color: #7f1d1d;'>
                <li style='color: #dc2626;'>🔬 专业图像处理</li>
                <li style='color: #dc2626;'>🇨🇳 思政教育融合</li>
                <li style='color: #dc2626;'>💡 创新实践平台</li>
                <li style='color: #dc2626;'>🚀 现代化技术栈</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        # 思政教育目标
        st.markdown("""
        <div style='background: linear-gradient(135deg, #fee2e2, #fecaca); padding: 20px; 
                    border-radius: 12px; border: 2px solid #dc2626; margin-bottom: 20px;
                    box-shadow: 0 4px 15px rgba(220, 38, 38, 0.2);'>
            <h5 style='color: #dc2626;'>💡 思政教育目标</h5>
            <p style='font-size: 0.9rem; color: #7f1d1d;'>培养具有：</p>
            <ul style='padding-left: 15px; font-size: 0.85rem; color: #7f1d1d;'>
                <li style='color: #dc2626;'>🎯 工匠精神</li>
                <li style='color: #dc2626;'>🔬 科学态度</li>
                <li style='color: #dc2626;'>💡 创新意识</li>
                <li style='color: #dc2626;'>🇨🇳 家国情怀</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        # 新增：今日思政金句
        st.markdown("""
        <div style='background: linear-gradient(135deg, #fef3c7, #fde68a); padding: 20px; 
                    border-radius: 12px; border: 2px solid #d4af37; margin-bottom: 20px;
                    box-shadow: 0 4px 15px rgba(212, 175, 55, 0.2);'>
            <h5 style='color: #b45309; text-align: center;'>💫 今日思政金句</h5>
            <p style='font-size: 0.9rem; color: #78350f; text-align: center; font-style: italic;'>
            "科技是国家强盛之基，创新是民族进步之魂。"
            </p>
            <p style='font-size: 0.8rem; color: #92400e; text-align: right; margin-top: 10px;'>
            —— 习近平
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # 系统信息
        st.markdown("---")
        st.markdown("**📊 系统信息**")
        st.text(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        st.text("状态: 🟢 正常运行")
        st.text("版本: v2.1.0")
        
        # 新增：用户进度
        st.markdown("---")
        st.markdown("**📈 学习进度**")
        progress = st.progress(65)
        st.caption("已完成 65% 的课程内容")


# ========== 登录/注册页面（新增核心模块） ==========
def login_page():
    """登录页面"""
    apply_modern_css()

    # 页面标题
    st.markdown('<h1 class="login-header">🔬 数字图像处理实验平台</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #666; font-size: 1.2rem;">🇨🇳 思政引领 · 科技赋能</p>',
                unsafe_allow_html=True)

    # 登录/注册切换状态
    if 'auth_mode' not in st.session_state:
        st.session_state.auth_mode = 'login'  # 默认登录模式

    # 登录卡片
    st.markdown('<div class="login-card">', unsafe_allow_html=True)

    # 切换按钮
    col1, col2 = st.columns(2)
    with col1:
        if st.button('📱 登录', use_container_width=True, key='login_tab',
                     type='primary' if st.session_state.auth_mode == 'login' else 'secondary'):
            st.session_state.auth_mode = 'login'
            st.session_state.auth_msg = ""  # 清空消息
    with col2:
        if st.button('✏️ 注册', use_container_width=True, key='register_tab',
                     type='primary' if st.session_state.auth_mode == 'register' else 'secondary'):
            st.session_state.auth_mode = 'register'
            st.session_state.auth_msg = ""  # 清空消息

    st.markdown('---', unsafe_allow_html=True)

    # 显示消息（成功/错误）
    if 'auth_msg' in st.session_state and st.session_state.auth_msg:
        if st.session_state.auth_mode == 'register' and "成功" in st.session_state.auth_msg:
            st.markdown(f'<div class="success-msg">{st.session_state.auth_msg}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="error-msg">{st.session_state.auth_msg}</div>', unsafe_allow_html=True)

    # 登录表单
    if st.session_state.auth_mode == 'login':
        st.subheader('🔐 用户登录', anchor=False)
        username = st.text_input('用户名', placeholder='请输入您的用户名', key='login_username')
        password = st.text_input('密码', type='password', placeholder='请输入您的密码', key='login_password')

        col1, col2 = st.columns([1, 3])
        with col2:
            if st.button('🚀 登录系统', use_container_width=True, key='login_btn', type='primary'):
                if not username or not password:
                    st.session_state.auth_msg = "用户名和密码不能为空！"
                    st.rerun()

                # 验证用户
                success, role = verify_user(username, password)
                if success:
                    # 登录成功，存储用户状态
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.session_state.role = role
                    st.session_state.auth_msg = ""
                    st.rerun()  # 刷新页面进入核心功能
                else:
                    st.session_state.auth_msg = "用户名或密码错误！"
                    st.rerun()

    # 注册表单
    else:
        st.subheader('📝 新用户注册', anchor=False)
        username = st.text_input('用户名', placeholder='请设置用户名（唯一）', key='reg_username')
        password = st.text_input('密码', type='password', placeholder='请设置密码（不少于6位）', key='reg_password')
        confirm_password = st.text_input('确认密码', type='password', placeholder='请再次输入密码',
                                         key='reg_confirm_pwd')

        # 角色选择
        role = st.selectbox('用户角色', ['student', 'admin'], key='reg_role')

        col1, col2 = st.columns([1, 3])
        with col2:
            if st.button('✅ 完成注册', use_container_width=True, key='register_btn', type='primary'):
                # 表单验证
                if not username or not password or not confirm_password:
                    st.session_state.auth_msg = "所有字段不能为空！"
                    st.rerun()
                if password != confirm_password:
                    st.session_state.auth_msg = "两次输入的密码不一致！"
                    st.rerun()
                if len(password) < 6:
                    st.session_state.auth_msg = "密码长度不能少于6位！"
                    st.rerun()

                # 添加用户到数据库
                success, msg = add_user(username, password, role)
                st.session_state.auth_msg = msg
                st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

    # 思政教育提示（底部）
    st.markdown("""
    <div style='background: linear-gradient(135deg, #fff9f9, #fff0f0);
                padding: 25px; border-radius: 15px; border: 2px solid var(--primary-red);
                margin: 30px auto; max-width: 500px; box-shadow: 0 6px 12px rgba(220, 38, 38, 0.15);'>
        <h4 style='color: var(--primary-red); text-align: center;'>🎯 思政引领</h4>
        <p style='text-align: left; font-size: 0.9rem; color: var(--dark-text);'>
        欢迎使用数字图像处理平台！本平台坚持<span style='color: var(--primary-red); font-weight: bold;'>思政教育融入专业实践</span>，
        旨在培养兼具<span style='color: var(--primary-red); font-weight: bold;'>专业技能</span>和<span style='color: var(--primary-red); font-weight: bold;'>家国情怀</span>的技术人才。
        请规范使用平台资源，践行科技报国使命。
        </p>
    </div>
    """, unsafe_allow_html=True)


def main():
    # 初始化会话状态（新增登录相关状态）
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False  # 未登录状态（核心标识）
    if 'auth_mode' not in st.session_state:
        st.session_state.auth_mode = 'login'  # 登录/注册切换模式
    if 'auth_msg' not in st.session_state:
        st.session_state.auth_msg = ""  # 登录/注册提示消息
    if 'username' not in st.session_state:
        st.session_state.username = ""  # 登录用户的用户名
    if 'role' not in st.session_state:
        st.session_state.role = ""  # 登录用户的角色（student/admin）
    if 'show_sample' not in st.session_state:
        st.session_state.show_sample = False  # 示例图像显示状态（沿用原有）

    # 核心：根据登录状态渲染不同页面
    if st.session_state.logged_in:
        # 已登录 → 渲染完整的平台主内容（保留原所有功能）
        apply_modern_css()

        # 主标题区域（原代码保留）
        st.markdown("""
        <div class='modern-header'>
            <h1>融思政 - 数字图像处理实验平台</h1>
            <p class='subtitle'>融国家之情怀，思技术之正道，育时代之新人</p>
        </div>
        """, unsafe_allow_html=True)

        # 渲染侧边栏（已修改，含用户信息和退出按钮）
        render_sidebar()

        # 平台统计信息（原代码保留）
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("👥 活跃用户", "1,234", "+12%")
        with col2:
            st.metric("🔬 实验完成", "456", "+8%")
        with col3:
            st.metric("📚 学习资源", "89", "+5")
        with col4:
            st.metric("🏆 优秀作品", "67", "+15%")

        # 两栏主要内容（核心功能模块，原代码保留）
        st.markdown("## 🚀 核心功能模块")
        col1, col2 = st.columns(2)
        with col1:
            # 图像处理实验室（原代码保留）
            st.markdown("""
            <div class='modern-nav-card lab'>
                <div class='nav-icon'>🔬</div>
                <h3>图像处理实验室</h3>
                <p>进入专业的数字图像处理实验环境<br>体验现代化图像处理技术</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button("进入实验室", key="lab_btn", use_container_width=True):
                st.switch_page("pages/1_🔬_图像处理实验室.py")

            # 学习资源中心（原代码保留）
            st.markdown("""
            <div class='modern-nav-card resources'>
                <div class='nav-icon'>📚</div>
                <h3>学习资源中心</h3>
                <p>获取丰富的学习资料和教程<br>提升专业技能和理论水平</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button("进入资源中心", key="resources_btn", use_container_width=True):
                st.switch_page("pages/2_📚_学习资源中心.py")

        with col2:
            # 我的思政足迹（原代码保留）
            st.markdown("""
            <div class='modern-nav-card footprint'>
                <div class='nav-icon'>📝</div>
                <h3>我的思政足迹</h3>
                <p>记录个人学习成长轨迹<br>内化价值感悟与心得体会</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button("查看足迹", key="footprint_btn", use_container_width=True):
                st.switch_page("pages/3_📝_我的思政足迹.py")

            # 成果展示（原代码保留）
            st.markdown("""
            <div class='modern-nav-card achievement'>
                <div class='nav-icon'>🏆</div>
                <h3>成果展示</h3>
                <p>展示优秀作品和学习成果<br>分享技术实践与创新应用</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button("查看成果", key="achievement_btn", use_container_width=True):
                st.switch_page("pages/4_🏆_成果展示.py")

        # 思政资源长廊（原代码保留）
        st.markdown("---")
        st.markdown(
            "<h2 style='text-align: center; color: #8B0000; margin-bottom: 40px; font-family: SimSun, serif;'>🇨🇳 思政资源长廊</h2>",
            unsafe_allow_html=True)

        # 引用卡片（原代码保留）
        st.markdown("""
        <div style='
            background: linear-gradient(135deg, #fefaf0, #fff);
            padding: 40px;
            border-radius: 20px;
            border-left: 6px solid #8B0000;
            margin: 20px 0;
            box-shadow: 0 8px 25px rgba(139, 0, 0, 0.1);
            position: relative;
        '>
            <div style='
                font-size: 1.5rem;
                line-height: 1.8;
                margin-bottom: 25px;
                color: #8B0000;
                text-align: left;
                font-weight: 400;
                font-family: SimSun, serif;
            '>"科学工作者要有坚定的信念，要相信科学，要坚持真理，要勇于创新，要为人民服务。我们要把科学技术的最新成就，最快地应用到生产实践中去。"</div>
            <div style='
                text-align: left;
                color: #8B0000;
                font-weight: 600;
                font-size: 1.2rem;
                font-family: SimSun, serif;
            '>—— 钱学森</div>
        </div>
        """, unsafe_allow_html=True)

        # 科学家卡片网格（原代码保留）
        st.markdown('<div class="modern-scientists-grid">', unsafe_allow_html=True)
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.markdown("""
            <div class='modern-scientist-card'>
                <div class='modern-scientist-avatar'>钱</div>
                <div class='modern-scientist-info'>
                    <h4>钱学森</h4>
                    <div class='modern-scientist-desc'>中国航天事业奠基人</div>
                    <div class='modern-achievement-badge'>五年归国路，十年两弹成</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='modern-scientist-card'>
                <div class='modern-scientist-avatar'>袁</div>
                <div class='modern-scientist-info'>
                    <h4>袁隆平</h4>
                    <div class='modern-scientist-desc'>杂交水稻之父</div>
                    <div class='modern-achievement-badge'>一粒种子，改变世界</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with col3:
            st.markdown("""
            <div class='modern-scientist-card'>
                <div class='modern-scientist-avatar'>孙</div>
                <div class='modern-scientist-info'>
                    <h4>孙家栋</h4>
                    <div class='modern-scientist-desc'>北斗卫星导航系统总设计师</div>
                    <div class='modern-achievement-badge'>一辈子一颗星</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with col4:
            st.markdown("""
            <div class='modern-scientist-card'>
                <div class='modern-scientist-avatar'>黄</div>
                <div class='modern-scientist-info'>
                    <h4>黄大年</h4>
                    <div class='modern-scientist-desc'>地球物理学家</div>
                    <div class='modern-achievement-badge'>振兴中华，乃我辈之责</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # 平台特色功能展示（原代码保留）
        st.markdown("---")
        st.markdown(
            "<h2 style='text-align: center; color: #8B0000; margin-bottom: 40px; font-family: SimSun, serif;'>✨ 平台特色功能</h2>",
            unsafe_allow_html=True)
        feature_col1, feature_col2, feature_col3 = st.columns(3)
        with feature_col1:
            st.markdown("""
            <div style='text-align: center; padding: 20px;'>
                <div style='font-size: 3rem; margin-bottom: 15px;'>🎯</div>
                <h4 style='color: #dc2626;'>精准思政融合</h4>
                <p style='color: #6b7280;'>将思政教育自然融入专业课程，实现价值引领与技术培养的完美结合</p>
            </div>
            """, unsafe_allow_html=True)
        with feature_col2:
            st.markdown("""
            <div style='text-align: center; padding: 20px;'>
                <div style='font-size: 3rem; margin-bottom: 15px;'>🚀</div>
                <h4 style='color: #dc2626;'>前沿技术实践</h4>
                <p style='color: #6b7280;'>基于Streamlit的现代化Web应用，提供沉浸式的图像处理学习体验</p>
            </div>
            """, unsafe_allow_html=True)
        with feature_col3:
            st.markdown("""
            <div style='text-align: center; padding: 20px;'>
                <div style='font-size: 3rem; margin-bottom: 15px;'>📊</div>
                <h4 style='color: #dc2626;'>学习数据分析</h4>
                <p style='color: #6b7280;'>实时追踪学习进度，个性化推荐资源，助力高效学习成长</p>
            </div>
            """, unsafe_allow_html=True)

    else:
        # 未登录 → 仅渲染登录页（调用新增的登录页面函数）
        login_page()


if __name__ == "__main__":
    main()
