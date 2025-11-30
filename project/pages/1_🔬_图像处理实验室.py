import streamlit as st
import cv2
import numpy as np
from PIL import Image
import io
from datetime import datetime

st.set_page_config(
    page_title="图像处理实验室 - 融思政平台",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 现代化实验室CSS
st.markdown("""
<style>
:root {
    --primary-red: #dc2626;
    --dark-red: #b91c1c;
    --light-red: #fef2f2;
    --accent-red: #ef4444;
    --gold: #f59e0b;
    --beige-light: #fefaf0;
    --beige-medium: #fdf6e3;
    --beige-dark: #faf0d9;
}

/* 整体页面背景 - 米色渐变 */
.stApp {
    background: linear-gradient(135deg, #fefaf0 0%, #fdf6e3 50%, #faf0d9 100%);
}

/* 顶部导航栏 */
.top-nav {
    background: linear-gradient(135deg, #dc2626 0%, #b91c1c 100%);
    padding: 20px 0;
    margin-bottom: 30px;
    border-radius: 0 0 20px 20px;
    box-shadow: 0 8px 32px rgba(220, 38, 38, 0.3);
    border-bottom: 3px solid #f59e0b;
}

.nav-container {
    max-width: 1200px;
    margin: 0 auto;
    display: flex;
    justify-content: center;
    gap: 10px;
    flex-wrap: wrap;
    padding: 0 20px;
}

.nav-btn {
    background: rgba(255, 255, 255, 0.15);
    color: white;
    border: 2px solid rgba(255, 255, 255, 0.3);
    padding: 12px 25px;
    border-radius: 25px;
    font-weight: 600;
    transition: all 0.3s ease;
    cursor: pointer;
    text-decoration: none;
    display: inline-block;
    text-align: center;
    min-width: 140px;
    backdrop-filter: blur(10px);
    font-size: 1rem;
}

.nav-btn:hover {
    background: rgba(255, 255, 255, 0.25);
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(255, 255, 255, 0.2);
    border-color: rgba(255, 255, 255, 0.5);
}

.nav-btn.active {
    background: rgba(255, 255, 255, 0.3);
    border-color: #f59e0b;
    box-shadow: 0 4px 15px rgba(245, 158, 11, 0.4);
}

.lab-header {
    background: linear-gradient(135deg, #dc2626 0%, #b91c1c 100%);
    color: white;
    padding: 40px 30px;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 30px;
    box-shadow: 0 8px 32px rgba(220, 38, 38, 0.3);
    border: 3px solid #f59e0b;
}

.lab-title {
    font-size: 2.5rem;
    margin-bottom: 10px;
    font-weight: bold;
}

.ideology-card {
    background: linear-gradient(135deg, #fef2f2, #fff);
    padding: 25px;
    border-radius: 15px;
    border: 2px solid #dc2626;
    margin: 20px 0;
    box-shadow: 0 6px 12px rgba(220, 38, 38, 0.15);
}

.info-card {
    background: linear-gradient(135deg, #fef2f2, #ffecec);
    padding: 20px;
    border-radius: 12px;
    border-left: 4px solid #dc2626;
    margin: 15px 0;
    box-shadow: 0 4px 6px rgba(220, 38, 38, 0.1);
}

.image-container {
    border: 3px solid #dc2626;
    border-radius: 12px;
    padding: 15px;
    background: white;
    box-shadow: 0 6px 12px rgba(0,0,0,0.1);
}

.stButton button {
    background: linear-gradient(135deg, #dc2626, #b91c1c);
    color: white;
    border: none;
    padding: 12px 24px;
    border-radius: 25px;
    font-weight: 600;
    box-shadow: 0 4px 15px rgba(220, 38, 38, 0.3);
    transition: all 0.3s ease;
}

.stButton button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(220, 38, 38, 0.4);
}

/* 侧边栏样式 - 米色渐变 */
section[data-testid="stSidebar"] {
    background: linear-gradient(135deg, #fdf6e3 0%, #faf0d9 50%, #f5e6c8 100%) !important;
}

.css-1d391kg {
    background: linear-gradient(135deg, #fdf6e3 0%, #faf0d9 50%, #f5e6c8 100%) !important;
}

.achievement-badge {
    background: linear-gradient(135deg, #f59e0b, #d97706);
    color: white;
    padding: 8px 16px;
    border-radius: 25px;
    font-weight: 600;
    box-shadow: 0 4px 12px rgba(212, 175, 55, 0.3);
    text-align: center;
    margin: 5px;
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
</style>
""", unsafe_allow_html=True)

def create_sample_image():
    """创建示例图像"""
    img = np.ones((400, 600, 3), dtype=np.uint8) * 255
    # 添加渐变背景
    for i in range(400):
        for j in range(600):
            img[i, j] = [255 - i//3, 255 - j//4, 255]
    
    # 添加文字
    cv2.putText(img, "数字图像处理实验室", (100, 150), 
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (220, 38, 38), 3)
    cv2.putText(img, "融思政平台示例图像", (150, 220), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (100, 100, 100), 2)
    cv2.putText(img, "践行工匠精神 · 培养科学素养", (120, 280), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (220, 38, 38), 2)
    return img

def apply_edge_detection(image, operator):
    """应用边缘检测"""
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image
    
    if operator == "Sobel":
        sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        processed = cv2.magnitude(sobelx, sobely)
    elif operator == "Canny":
        processed = cv2.Canny(gray, 50, 150)
    else:  # Laplacian
        processed = cv2.Laplacian(gray, cv2.CV_64F)
    
    return cv2.normalize(processed, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

def apply_filter(image, filter_type, kernel_size):
    """应用滤波器"""
    if filter_type == "中值滤波":
        return cv2.medianBlur(image, kernel_size)
    else:  # 均值滤波
        kernel = np.ones((kernel_size, kernel_size), np.float32) / (kernel_size * kernel_size)
        return cv2.filter2D(image, -1, kernel)

def provide_download_button(image, filename, button_text):
    """提供下载按钮"""
    try:
        if len(image.shape) == 2:
            image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
        
        image_pil = Image.fromarray(image)
        buffered = io.BytesIO()
        image_pil.save(buffered, format="JPEG", quality=95)
        
        st.download_button(
            label=button_text,
            data=buffered.getvalue(),
            file_name=filename,
            mime="image/jpeg",
            use_container_width=True
        )
    except Exception as e:
        st.error(f"下载功能出错: {str(e)}")

def apply_operator(image, operator):
    """应用微分算子"""
    # 转换为灰度图像
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    if operator == "Sobel (一阶)":
        # Sobel算子
        sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        processed = cv2.magnitude(sobelx, sobely).astype(np.uint8)

    elif operator == "Prewitt (一阶)":
        # Prewitt算子
        kernelx = np.array([[1, 1, 1], [0, 0, 0], [-1, -1, -1]])
        kernely = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])
        prewittx = cv2.filter2D(gray.astype(np.float32), -1, kernelx)
        prewitty = cv2.filter2D(gray.astype(np.float32), -1, kernely)
        processed = cv2.magnitude(prewittx, prewitty).astype(np.uint8)

    elif operator == "Roberts (一阶)":
        # Roberts算子
        kernelx = np.array([[1, 0], [0, -1]])
        kernely = np.array([[0, 1], [-1, 0]])
        robertsx = cv2.filter2D(gray.astype(np.float32), -1, kernelx)
        robertsy = cv2.filter2D(gray.astype(np.float32), -1, kernely)
        processed = cv2.magnitude(robertsx, robertsy).astype(np.uint8)

    elif operator == "Laplacian (二阶)":
        # Laplacian算子
        processed = cv2.Laplacian(gray, cv2.CV_64F).astype(np.uint8)

    # 将处理后的图像转换回BGR格式以便显示
    processed = cv2.cvtColor(processed, cv2.COLOR_GRAY2BGR)

    return processed

def apply_piecewise_linear_transformation(image, a, b, c, d):
    """应用分段线性变换"""
    # 转换为灰度图像
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 将图像归一化到[0, 1]
    gray_normalized = gray.astype(np.float32) / 255.0

    # 分段线性变换
    transformed = np.zeros_like(gray_normalized)
    transformed[gray_normalized < a] = gray_normalized[gray_normalized < a] * (b / a)
    transformed[(gray_normalized >= a) & (gray_normalized < c)] = gray_normalized[(gray_normalized >= a) & (
            gray_normalized < c)] * ((d - b) / (c - a)) + b
    transformed[gray_normalized >= c] = gray_normalized[gray_normalized >= c] * ((1 - d) / (1 - c)) + d

    # 将图像恢复到[0, 255]
    transformed = (transformed * 255).astype(np.uint8)

    # 将变换后的图像转换回BGR格式以便显示
    transformed = cv2.cvtColor(transformed, cv2.COLOR_GRAY2BGR)

    return transformed

def apply_sampling(image, sample_ratio):
    """应用图像采样"""
    # 转换为灰度图像
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 获取原始图像尺寸
    height, width = gray.shape

    # 计算采样后的图像尺寸
    sampled_height = height // sample_ratio
    sampled_width = width // sample_ratio

    # 采样后的图像
    sampled = cv2.resize(gray, (sampled_width, sampled_height), interpolation=cv2.INTER_NEAREST)

    # 将采样后的图像转换回BGR格式以便显示
    sampled = cv2.cvtColor(sampled, cv2.COLOR_GRAY2BGR)

    return sampled

def apply_quantization(image, quantization_level):
    """应用图像量化"""
    # 转换为灰度图像
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 量化
    quantized = np.uint8(np.floor(gray / (256 / quantization_level)) * (256 / quantization_level))

    # 将量化后的图像转换回BGR格式以便显示
    quantized = cv2.cvtColor(quantized, cv2.COLOR_GRAY2BGR)

    return quantized

def apply_rgb_segmentation(image, lower_thresh, upper_thresh):
    """应用RGB分割"""
    # 创建一个掩码，其中满足阈值条件的像素为白色，其余为黑色
    lower = np.array([lower_thresh, lower_thresh, lower_thresh])
    upper = np.array([upper_thresh, upper_thresh, upper_thresh])
    mask = cv2.inRange(image, lower, upper)

    # 应用掩码到原始图像
    segmented = cv2.bitwise_and(image, image, mask=mask)

    return segmented

# 渲染侧边栏
def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #dc2626, #b91c1c); color: white; 
                    padding: 25px; border-radius: 15px; text-align: center; margin-bottom: 25px;
                    box-shadow: 0 6px 12px rgba(220, 38, 38, 0.3); border: 2px solid #f59e0b;'>
            <h3 style='margin: 0;'>🔬 图像处理实验室</h3>
            <p style='margin: 10px 0 0 0;'>技术报国 · 创新发展 · 思政引领</p>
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
        
        # 思政学习进度
        st.markdown("### 📚 思政学习进度")
        
        ideology_progress = [
            {"name": "工匠精神", "icon": "🔧", "progress": 85},
            {"name": "科学态度", "icon": "🔬", "progress": 78},
            {"name": "创新意识", "icon": "💡", "progress": 82},
            {"name": "责任担当", "icon": "⚖️", "progress": 88}
        ]
        
        for item in ideology_progress:
            st.markdown(f"**{item['icon']} {item['name']}**")
            st.progress(item['progress'] / 100)
        
        st.markdown("---")
        
        # 思政理论学习
        st.markdown("### 🎯 思政理论学习")
        theory_topics = [
            "图像处理中的工匠精神",
            "科技创新与国家发展",
            "技术伦理与社会责任",
            "科学家精神传承"
        ]
        
        for topic in theory_topics:
            if st.button(f"📖 {topic}", key=f"theory_{topic}", use_container_width=True):
                st.info(f"开始学习：{topic}")
        
        st.markdown("---")
        
        # 实验指南
        st.markdown("""
        <div class='info-card'>
            <h4>📚 实验指南</h4>
            <ol style='padding-left: 20px;'>
                <li>选择实验模块</li>
                <li>上传图像文件</li>
                <li>调整处理参数</li>
                <li>查看实时效果</li>
                <li>记录学习感悟</li>
            </ol>
            <p><strong>支持格式：</strong> JPG, PNG, JPEG</p>
        </div>
        """, unsafe_allow_html=True)
        
        # 思政教育提示
        st.markdown("""
        <div class='ideology-card'>
            <h5>💡 思政教育提示</h5>
            <p style='font-size: 0.9rem;'>在技术学习中培养：</p>
            <ul style='padding-left: 15px; font-size: 0.85rem;'>
                <li>🎯 精益求精的工匠精神</li>
                <li>🔬 实事求是的科学态度</li>
                <li>💡 创新发展的时代担当</li>
                <li>🇨🇳 科技报国的家国情怀</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        # 快速开始示例
        if st.button("查看示例图像", use_container_width=True):
            sample_image = create_sample_image()
            st.image(sample_image, caption="示例图像", use_container_width=True)
        
        # 系统信息
        st.markdown("---")
        st.markdown("**📊 系统信息**")
        st.text(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        st.text("状态: 🟢 正常运行")
        st.text("版本: v2.1.0")

# 实验室头部
st.markdown("""
<div class='lab-header'>
    <h1 class='lab-title'>🔬 数字图像处理实验室</h1>
    <p style='font-size: 1.3rem; opacity: 0.95;'>融合现代化图像处理实践平台 · 践行工匠精神 · 培养科学素养</p>
</div>
""", unsafe_allow_html=True)

# 渲染侧边栏
render_sidebar()

# 创建选项卡
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🔬 图像增强", 
    "📐 边缘检测", 
    "🔄 线性变换", 
    "✨ 图像锐化",
    "📊 采样与量化",
    "🎨 彩色图像分割"
])

with tab1:
    st.markdown("### 🔬 图像增强处理")
    
    # 思政教育卡片
    st.markdown("""
    <div class='ideology-card'>
        <h4>🎯 思政关联：精益求精的工匠精神</h4>
        <p style='text-align: left;'>
        <strong>图像增强技术</strong>体现了<strong style='color: #dc2626;'>精益求精</strong>的工匠精神，
        通过不断优化细节，追求更高质量的图像效果，这正体现了社会主义核心价值观中的<strong style='color: #dc2626;'>敬业</strong>精神。
        在技术学习中，我们要发扬这种一丝不苟、追求卓越的精神品质。
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "📤 选择图像文件", 
        type=["jpg", "jpeg", "png"], 
        key="enhancement_upload"
    )

    if uploaded_file is not None:
        try:
            image = Image.open(uploaded_file)
            image = np.array(image)
            
            col1, col2 = st.columns([2, 1])
            with col1:
                st.markdown('<div class="image-container">', unsafe_allow_html=True)
                st.image(image, caption="原始图像", use_container_width=True)
                st.markdown('</div>', unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                <div class='info-card'>
                    <h5>📊 图像信息</h5>
                    <p><strong>尺寸：</strong>{image.shape[1]} × {image.shape[0]}</p>
                    <p><strong>通道：</strong>{image.shape[2] if len(image.shape) > 2 else 1}</p>
                </div>
                """, unsafe_allow_html=True)
            
            # 处理选项
            operator = st.selectbox(
                "选择微分算子",
                ("Sobel (一阶)", "Prewitt (一阶)", "Roberts (一阶)", "Laplacian (二阶)"),
                key="selectbox_enhancement"
            )
            
            if st.button("处理图像", key="button_enhancement", use_container_width=True):
                with st.spinner("处理中..."):
                    processed_image = apply_operator(image, operator)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.image(image, caption="原始图像", use_container_width=True)
                with col2:
                    st.image(processed_image, caption=f"使用{operator}处理后的图像", use_container_width=True)
                
                provide_download_button(processed_image, f"enhanced_{operator}.jpg", "下载处理结果")
                    
        except Exception as e:
            st.error(f"处理失败：{str(e)}")
    else:
        st.info("请上传图像文件开始处理")

with tab2:
    st.markdown("### 📐 边缘检测分析")
    
    st.markdown("""
    <div class='ideology-card'>
        <h4>🎯 思政关联：明辨是非的边界意识</h4>
        <p style='text-align: left;'>
        <strong>边缘检测技术</strong>帮助我们识别事物的<strong style='color: #dc2626;'>边界和特征</strong>，
        这启示我们在工作和学习中要善于把握事物的本质和关键，体现了<strong style='color: #dc2626;'>明辨是非</strong>的能力。
        在人生道路上，我们要明确道德底线，坚守原则边界。
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("上传图像", type=["jpg", "jpeg", "png"], key="edge_upload")

    if uploaded_file is not None:
        try:
            image = Image.open(uploaded_file)
            image = np.array(image)
            
            st.image(image, caption="原始图像", use_container_width=True)

            operator = st.selectbox("选择边缘检测算子", ["Sobel", "Canny", "Laplacian", "Roberts", "Prewitt"])
            
            if st.button("开始边缘检测", use_container_width=True):
                with st.spinner("检测边缘中..."):
                    if operator in ["Sobel", "Canny", "Laplacian"]:
                        edge_image = apply_edge_detection(image, operator)
                    else:
                        edge_image = apply_operator(image, f"{operator} (一阶)")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.image(image, caption="原始图像", use_container_width=True)
                with col2:
                    st.image(edge_image, caption=f"{operator}边缘检测", use_container_width=True)
                
                provide_download_button(edge_image, f"edge_{operator}.jpg", "下载边缘检测结果")

        except Exception as e:
            st.error(f"边缘检测失败：{str(e)}")
    else:
        st.info("请上传图像文件开始处理")

with tab3:
    st.markdown("### 🔄 线性变换处理")
    
    st.markdown("""
    <div class='ideology-card'>
        <h4>🎯 思政关联：遵循规律的科学精神</h4>
        <p style='text-align: left;'>
        <strong>线性变换</strong>体现了<strong style='color: #dc2626;'>规律性和可预测性</strong>，
        这启示我们做事要遵循客观规律，体现了<strong style='color: #dc2626;'>科学精神</strong>和
        <strong style='color: #dc2626;'>实事求是</strong>的原则。
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("上传图像", type=["jpg", "jpeg", "png"], key="linear_upload")

    if uploaded_file is not None:
        try:
            image = Image.open(uploaded_file)
            image = np.array(image)
            
            st.image(image, caption="原始图像", use_container_width=True)

            processing_type = st.selectbox("选择处理类型", ["平滑处理", "分段线性变换"])
            
            if processing_type == "平滑处理":
                filter_type = st.selectbox("选择滤波类型", ["中值滤波", "均值滤波"])
                kernel_size = st.slider("滤波核大小", 3, 15, 5, 2)
                
                if st.button("应用滤波处理", use_container_width=True):
                    with st.spinner("处理中..."):
                        filtered_image = apply_filter(image, filter_type, kernel_size)
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.image(image, caption="原始图像", use_container_width=True)
                    with col2:
                        st.image(filtered_image, caption=f"{filter_type}结果", use_container_width=True)
                    
                    provide_download_button(filtered_image, f"filtered_{filter_type}.jpg", "下载滤波结果")
            
            else:  # 分段线性变换
                a = st.slider("a", 0.0, 1.0, 0.3, 0.01)
                b = st.slider("b", 0.0, 1.0, 0.6, 0.01)
                c = st.slider("c", 0.0, 1.0, 0.1, 0.01)
                d = st.slider("d", 0.0, 1.0, 0.9, 0.01)
                
                if st.button("应用分段线性变换", use_container_width=True):
                    with st.spinner("处理中..."):
                        transformed_image = apply_piecewise_linear_transformation(image, a, b, c, d)
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.image(image, caption="原始图像", use_container_width=True)
                    with col2:
                        st.image(transformed_image, caption="分段线性变换结果", use_container_width=True)
                    
                    provide_download_button(transformed_image, "piecewise_linear.jpg", "下载变换结果")

        except Exception as e:
            st.error(f"处理失败：{str(e)}")
    else:
        st.info("请上传图像文件开始处理")

with tab4:
    st.markdown("### ✨ 图像锐化增强")
    
    st.markdown("""
    <div class='ideology-card'>
        <h4>🎯 思政关联：抓住重点的敏锐观察</h4>
        <p style='text-align: left;'>
        <strong>图像锐化</strong>让细节更加<strong style='color: #dc2626;'>清晰鲜明</strong>，
        这启示我们在观察事物时要<strong style='color: #dc2626;'>抓住重点、明辨细节</strong>，
        培养敏锐的观察力和判断力。
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("上传图像", type=["jpg", "jpeg", "png"], key="sharpening_upload")

    if uploaded_file is not None:
        try:
            image = Image.open(uploaded_file)
            image = np.array(image)
            
            st.image(image, caption="原始图像", use_container_width=True)

            sharpening_type = st.selectbox("选择锐化方法", ["拉普拉斯锐化", "非锐化掩蔽"])
            
            if st.button("应用锐化处理", use_container_width=True):
                with st.spinner("锐化处理中..."):
                    if sharpening_type == "拉普拉斯锐化":
                        kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
                        sharpened = cv2.filter2D(image, -1, kernel)
                    else:  # 非锐化掩蔽
                        gaussian = cv2.GaussianBlur(image, (0, 0), 3)
                        sharpened = cv2.addWeighted(image, 1.5, gaussian, -0.5, 0)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.image(image, caption="原始图像", use_container_width=True)
                with col2:
                    st.image(sharpened, caption=f"{sharpening_type}结果", use_container_width=True)
                
                provide_download_button(sharpened, f"sharpened_{sharpening_type}.jpg", "下载锐化结果")

        except Exception as e:
            st.error(f"锐化失败：{str(e)}")
    else:
        st.info("请上传图像文件开始处理")

with tab5:
    st.markdown("### 📊 图像采样与量化")
    
    st.markdown("""
    <div class='ideology-card'>
        <h4>🎯 思政关联：把握全局与细节的辩证思维</h4>
        <p style='text-align: left;'>
        <strong>采样与量化</strong>体现了信息处理的<strong style='color: #dc2626;'>层次性和选择性</strong>，
        这启示我们在处理复杂问题时要善于<strong style='color: #dc2626;'>把握全局与细节的关系</strong>，
        既要看到整体，又要关注关键细节。
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("上传图像", type=["jpg", "jpeg", "png"], key="saq_upload")

    if uploaded_file is not None:
        try:
            image = Image.open(uploaded_file)
            image = np.array(image)
            
            st.image(image, caption="原始图像", use_container_width=True)

            processing_type = st.selectbox("选择处理类型", ["图像采样", "图像量化"])
            
            if processing_type == "图像采样":
                sample_ratio = st.slider("选择采样分辨率", 2, 10, 2, 1)
                
                if st.button("应用采样", use_container_width=True):
                    with st.spinner("采样处理中..."):
                        sampled_image = apply_sampling(image, sample_ratio)
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.image(image, caption="原始图像", use_container_width=True)
                    with col2:
                        st.image(sampled_image, caption=f"采样后的图像 (分辨率: 1/{sample_ratio})", use_container_width=True)
                    
                    provide_download_button(sampled_image, "sampled_image.jpg", "下载采样结果")
            
            else:  # 图像量化
                quantization_level = st.slider("选择量化等级", 2, 256, 64, 1)
                
                if st.button("应用量化", use_container_width=True):
                    with st.spinner("量化处理中..."):
                        quantized_image = apply_quantization(image, quantization_level)
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.image(image, caption="原始图像", use_container_width=True)
                    with col2:
                        st.image(quantized_image, caption=f"量化后的图像 (灰度级: {quantization_level})", use_container_width=True)
                    
                    provide_download_button(quantized_image, "quantized_image.jpg", "下载量化结果")

        except Exception as e:
            st.error(f"处理失败：{str(e)}")
    else:
        st.info("请上传图像文件开始处理")

with tab6:
    st.markdown("### 🎨 彩色图像分割")
    
    st.markdown("""
    <div class='ideology-card'>
        <h4>🎯 思政关联：多元统一的整体观念</h4>
        <p style='text-align: left;'>
        <strong>彩色图像分割</strong>体现了<strong style='color: #dc2626;'>多元统一</strong>的思想，
        不同的颜色分量既保持独立性又构成整体，这启示我们要在多样性中寻求统一，
        在统一中保持特色，体现了<strong style='color: #dc2626;'>和谐发展</strong>的理念。
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("上传图像", type=["jpg", "jpeg", "png"], key="cis_upload")

    if uploaded_file is not None:
        try:
            image = Image.open(uploaded_file)
            image = np.array(image)
            
            st.image(image, caption="原始图像", use_container_width=True)

            color_space = st.selectbox("选择颜色空间", ["RGB", "HSI"])
            
            if color_space == "RGB":
                if st.button("显示RGB分量", use_container_width=True):
                    r, g, b = cv2.split(image)
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.image(r, caption="R分量", use_container_width=True)
                    with col2:
                        st.image(g, caption="G分量", use_container_width=True)
                    with col3:
                        st.image(b, caption="B分量", use_container_width=True)
                
                lower_thresh = st.slider("选择下界阈值", 0, 255, 50)
                upper_thresh = st.slider("选择上界阈值", 0, 255, 200)
                
                if st.button("应用RGB分割", use_container_width=True):
                    with st.spinner("分割处理中..."):
                        segmented_image = apply_rgb_segmentation(image, lower_thresh, upper_thresh)
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.image(image, caption="原始图像", use_container_width=True)
                    with col2:
                        st.image(segmented_image, caption="RGB分割结果", use_container_width=True)
                    
                    provide_download_button(segmented_image, "rgb_segmented.jpg", "下载分割结果")
            
            else:  # HSI
                if st.button("显示HSI分量", use_container_width=True):
                    hsi_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
                    h, s, i = cv2.split(hsi_image)
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.image(h, caption="H分量", use_container_width=True)
                    with col2:
                        st.image(s, caption="S分量", use_container_width=True)
                    with col3:
                        st.image(i, caption="I分量", use_container_width=True)

        except Exception as e:
            st.error(f"处理失败：{str(e)}")
    else:
        st.info("请上传图像文件开始处理")

# 底部思政总结
st.markdown("---")
st.markdown("""
<div class='ideology-card'>
    <h3>🌟 思政学习总结</h3>
    <p style='text-align: center; font-size: 1.1rem;'>
    通过图像处理实验，我们不仅学习技术知识，更重要的是培养<strong style='color: #dc2626;'>工匠精神、科学态度、创新意识和责任担当</strong>，
    将个人成长与国家发展紧密结合，为实现科技强国目标贡献力量。
    </p>
</div>
""", unsafe_allow_html=True)
