import streamlit as st
from datetime import datetime, timedelta
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

st.set_page_config(
    page_title="我的思政足迹", 
    page_icon="📝", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# 现代化米色思政主题CSS
def apply_modern_css():
    st.markdown("""
    <style>
    /* 现代化米色主题变量 */
    :root {
        --primary-red: #dc2626;
        --dark-red: #b91c1c;
        --accent-red: #ef4444;
        --beige-light: #fefaf0;
        --beige-medium: #fdf6e3;
        --beige-dark: #faf0d9;
        --gold: #d4af37;
        --light-gold: #fef3c7;
        --dark-text: #1f2937;
        --light-text: #6b7280;
        --card-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1);
        --hover-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.15);
    }
    
    /* 整体页面背景 - 米色渐变 */
    .stApp {
        background: linear-gradient(135deg, #fefaf0 0%, #fdf6e3 50%, #faf0d9 100%);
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
    
    .main-title {
        font-size: 2.5rem;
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
    
    /* 足迹卡片样式 */
    .footprint-card {
        background: linear-gradient(135deg, #fff, var(--beige-light));
        padding: 30px;
        border-radius: 20px;
        border-left: 5px solid var(--primary-red);
        margin: 20px 0;
        box-shadow: var(--card-shadow);
        transition: all 0.3s ease;
        border: 1px solid #e5e7eb;
    }
    
    .footprint-card:hover {
        transform: translateY(-5px);
        box-shadow: var(--hover-shadow);
    }
    
    .record-item {
        background: linear-gradient(135deg, #fff, var(--beige-light));
        padding: 25px;
        border-radius: 15px;
        margin: 15px 0;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        transition: all 0.3s ease;
    }
    
    .record-item:hover {
        transform: translateX(5px);
        box-shadow: var(--hover-shadow);
    }
    
    .section-title {
        color: var(--primary-red);
        font-size: 2rem;
        margin: 30px 0 20px 0;
        border-bottom: 3px solid #e5e7eb;
        padding-bottom: 10px;
        font-weight: 700;
    }
    
    /* 现代化按钮 */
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
    
    /* 侧边栏样式 - 米色渐变 */
    section[data-testid="stSidebar"] {
        background: linear-gradient(135deg, #fdf6e3 0%, #faf0d9 50%, #f5e6c8 100%) !important;
    }
    
    .css-1d391kg {
        background: linear-gradient(135deg, #fdf6e3 0%, #faf0d9 50%, #f5e6c8 100%) !important;
    }
    
    /* 徽章样式 */
    .badge {
        display: inline-block;
        background: linear-gradient(135deg, var(--primary-red), var(--accent-red));
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        margin: 2px;
    }
    
    .badge.blue {
        background: linear-gradient(135deg, #3b82f6, #1d4ed8);
    }
    
    .badge.green {
        background: linear-gradient(135deg, #10b981, #047857);
    }
    
    .badge.yellow {
        background: linear-gradient(135deg, #f59e0b, #d97706);
    }
    
    .badge.purple {
        background: linear-gradient(135deg, #8b5cf6, #7c3aed);
    }
    
    /* 成就徽章 */
    .achievement-badge {
        background: linear-gradient(135deg, var(--gold), #b8860b);
        color: white;
        padding: 8px 16px;
        border-radius: 25px;
        font-weight: 600;
        box-shadow: 0 4px 12px rgba(212, 175, 55, 0.3);
        text-align: center;
        margin: 5px;
    }
    
    /* 删除按钮样式 */
    .delete-btn {
        background: linear-gradient(135deg, #ef4444, #dc2626) !important;
        color: white !important;
        border: none !important;
        padding: 8px 16px !important;
        border-radius: 20px !important;
        font-weight: 600 !important;
        font-size: 0.8rem !important;
        margin-top: 10px !important;
    }
    
    /* 查看按钮样式 */
    .view-btn {
        background: linear-gradient(135deg, #3b82f6, #1d4ed8) !important;
        color: white !important;
        border: none !important;
        padding: 8px 16px !important;
        border-radius: 20px !important;
        font-weight: 600 !important;
        font-size: 0.8rem !important;
        margin-top: 10px !important;
        margin-right: 8px !important;
    }
    
    /* 响应式设计 */
    @media (max-width: 768px) {
        .main-title {
            font-size: 2rem;
        }
        .subtitle {
            font-size: 1.1rem;
        }
        .footprint-card {
            padding: 20px;
        }
    }
    </style>
    """, unsafe_allow_html=True)

# 初始化session state
if 'learning_records' not in st.session_state:
    st.session_state.learning_records = []

if 'view_record_id' not in st.session_state:
    st.session_state.view_record_id = None

# 渲染侧边栏
def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #dc2626, #b91c1c); color: white; 
            padding: 25px; border-radius: 15px; text-align: center; margin-bottom: 25px;
            box-shadow: 0 6px 12px rgba(220, 38, 38, 0.3);'>
            <h3>📝 思政足迹</h3>
            <p style='margin: 10px 0 0 0; font-size: 1rem;'>记录成长 · 内化价值 · 见证进步</p>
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
        
        # 个人成就统计
        st.markdown("### 🏆 个人成就")
        
        achievements = [
            {"name": "学习先锋", "icon": "🚀", "progress": 85},
            {"name": "技术达人", "icon": "💻", "progress": 70},
            {"name": "思政标兵", "icon": "🇨🇳", "progress": 90},
            {"name": "创新之星", "icon": "💡", "progress": 65}
        ]
        
        for achievement in achievements:
            st.markdown(f"**{achievement['icon']} {achievement['name']}**")
            st.progress(achievement['progress'] / 100)
        
        st.markdown("---")
        
        # 学习提醒
        st.markdown("### ⏰ 学习提醒")
        st.info("""
        📅 **今日建议：**
        - 完成图像分割实验
        - 阅读科学家故事
        - 撰写技术感悟
        """)
        
        # 记录指南
        st.markdown("""
        <div style='background: linear-gradient(135deg, #fee2e2, #fecaca); padding: 20px; 
                    border-radius: 12px; border-left: 4px solid #dc2626; margin-bottom: 20px;
                    box-shadow: 0 4px 15px rgba(220, 38, 38, 0.2);'>
            <h4 style='color: #dc2626;'>📝 记录指南</h4>
            <ol style='padding-left: 20px; color: #7f1d1d;'>
                <li style='color: #dc2626;'>记录学习主题</li>
                <li style='color: #dc2626;'>关联思政元素</li>
                <li style='color: #dc2626;'>撰写心得体会</li>
                <li style='color: #dc2626;'>总结技术收获</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
        
        # 系统信息
        st.markdown("---")
        st.markdown("**📊 系统信息**")
        st.text(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        st.text("状态: 🟢 正常运行")
        st.text("版本: v2.1.0")

# 生成模拟学习数据
def generate_sample_data():
    topics = [
        "图像边缘检测技术", "数字图像增强方法", "计算机视觉基础", 
        "OpenCV实战应用", "图像分割算法", "特征提取技术",
        "机器学习在图像处理中的应用", "深度学习与计算机视觉"
    ]
    
    ideologies = ["工匠精神", "科学态度", "创新意识", "家国情怀", "团队合作", "责任担当", "追求卓越", "技术报国"]
    
    reflections = [
        "通过本次学习，我深刻体会到技术研发需要精益求精的工匠精神。每一个参数的调整，每一行代码的优化，都体现了对完美的追求。",
        "科学态度的培养让我明白，图像处理不仅是技术活，更是科学探索。需要严谨的实验设计和数据分析。",
        "创新意识的激发让我在传统算法基础上进行了改进，这种突破常规的思维方式让我受益匪浅。",
        "学习过程中，我深深感受到科技工作者的家国情怀。我们要用所学技术为国家发展贡献力量。",
        "团队合作让我认识到，优秀的技术成果往往来自于集体的智慧和协作。",
        "作为新时代的技术人才，我们要勇于承担技术发展的责任，用技术解决实际问题。"
    ]
    
    data = []
    for i in range(30):
        date = datetime.now() - timedelta(days=29-i)
        topic = np.random.choice(topics)
        ideology = np.random.choice(ideologies)
        duration = round(np.random.uniform(0.5, 4.0), 1)
        reflection = np.random.choice(reflections)
        
        data.append({
            'date': date,
            'topic': topic,
            'ideology': ideology,
            'duration': duration,
            'reflection': reflection,
            'rating': np.random.randint(3, 6)
        })
    
    return data

# 查看记录详情
def view_record_detail(record_id):
    if record_id is not None and record_id < len(st.session_state.learning_records):
        record = st.session_state.learning_records[record_id]
        
        st.markdown(f"""
        <div class='footprint-card'>
            <h2>📋 学习记录详情</h2>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"**📅 学习日期:** {record['date']}")
            st.markdown(f"**🎯 学习主题:** {record['topic']}")
            st.markdown(f"**📖 学习类型:** {record['type']}")
        
        with col2:
            st.markdown(f"**⏰ 学习时长:** {record['duration']} 小时")
            st.markdown(f"**⭐ 学习满意度:** {'★' * record['satisfaction']}")
            st.markdown(f"**🇨🇳 思政关联:** {', '.join(record['ideology'])}")
        
        st.markdown("---")
        st.markdown(f"**💭 心得体会:**")
        st.info(record['reflection'])
        
        if record.get('tech_gains'):
            st.markdown(f"**💻 技术收获:**")
            st.success(record['tech_gains'])
        
        st.markdown(f"**🕒 记录时间:** {record['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}")
        
        # 返回按钮
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("↩️ 返回记录列表", use_container_width=True):
                st.session_state.view_record_id = None
                st.rerun()

# 删除记录
def delete_record(record_id):
    if record_id is not None and record_id < len(st.session_state.learning_records):
        del st.session_state.learning_records[record_id]
        st.success("✅ 记录已成功删除！")
        st.rerun()

# 主页面内容
def main():
    # 应用CSS样式
    apply_modern_css()
    
    # 页面标题
    st.markdown("""
    <div class='modern-header'>
        <h1>📝 我的思政足迹</h1>
        <p class='subtitle'>记录技术成长之路 · 内化思政价值感悟 · 见证全面发展历程</p>
    </div>
    """, unsafe_allow_html=True)
    
    # 渲染侧边栏
    render_sidebar()
    
    # 如果正在查看详情，显示详情页面
    if st.session_state.view_record_id is not None:
        view_record_detail(st.session_state.view_record_id)
        return
    
    # 学习统计
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("🎯 总学习时长", "86小时", "+12小时")
    with col2:
        st.metric("🔬 完成实验", "24个", "+3个")
    with col3:
        st.metric("💭 思政感悟", f"{len(st.session_state.learning_records)}篇", f"+{len(st.session_state.learning_records)}篇")
    with col4:
        st.metric("📈 学习连续", "21天", "+3天")
    
    # 使用标签页组织内容
    tab1, tab2, tab3, tab4 = st.tabs(["✍️ 记录感悟", "📊 学习分析", "📚 历史记录", "🏆 成长成就"])
    
    with tab1:
        st.markdown('<div class="section-title">✍️ 记录学习感悟</div>', unsafe_allow_html=True)
        
        with st.form("learning_record", clear_on_submit=True):
            col1, col2 = st.columns(2)
            
            with col1:
                date = st.date_input("📅 学习日期", datetime.now())
                topic = st.text_input("🎯 学习主题", placeholder="例如：图像边缘检测技术与工匠精神")
                learning_type = st.selectbox(
                    "📖 学习类型",
                    ["技术实验", "理论学习", "项目实践", "思政学习", "技术研讨", "创新探索"]
                )
            
            with col2:
                ideology_connection = st.multiselect(
                    "🇨🇳 思政关联",
                    ["工匠精神", "科学态度", "创新意识", "家国情怀", "团队合作", "责任担当", "追求卓越", "技术报国"],
                    default=["工匠精神"]
                )
                learning_time = st.slider("⏰ 学习时长(小时)", 0.5, 8.0, 2.0, 0.5)
                satisfaction = st.slider("⭐ 学习满意度", 1, 5, 4)
            
            reflection = st.text_area(
                "💭 心得体会", 
                placeholder="""
请详细记录您的学习收获、技术体会和思政感悟...

例如：
1. 技术层面：掌握了什么新技术？解决了什么技术难题？
2. 思想层面：对工匠精神/科学态度等有什么新的理解？
3. 实践层面：如何将思政元素融入技术实践？
4. 成长层面：这次学习对个人成长有什么帮助？
                """,
                height=200
            )
            
            # 技术收获
            tech_gains = st.text_area(
                "💻 技术收获",
                placeholder="记录具体的技术知识点、算法理解、代码实现等...",
                height=100
            )
            
            submitted = st.form_submit_button("💾 提交学习记录", use_container_width=True)
            if submitted:
                if reflection.strip():
                    new_record = {
                        'date': date,
                        'topic': topic,
                        'type': learning_type,
                        'ideology': ideology_connection,
                        'duration': learning_time,
                        'satisfaction': satisfaction,
                        'reflection': reflection,
                        'tech_gains': tech_gains,
                        'timestamp': datetime.now()
                    }
                    st.session_state.learning_records.append(new_record)
                    st.success("🎉 学习记录已成功提交！您的成长足迹又增添了一笔宝贵经历。")
                    st.balloons()
                else:
                    st.error("❌ 请填写心得体会内容")
    
    with tab2:
        st.markdown('<div class="section-title">📊 学习数据分析</div>', unsafe_allow_html=True)
        
        # 生成样本数据用于展示
        sample_data = generate_sample_data()
        df = pd.DataFrame(sample_data)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # 学习时长趋势图
            weekly_data = df.groupby(pd.Grouper(key='date', freq='W'))['duration'].sum().reset_index()
            fig1 = px.line(
                weekly_data, 
                x='date', 
                y='duration',
                title='📈 每周学习时长趋势',
                labels={'date': '日期', 'duration': '学习时长(小时)'}
            )
            fig1.update_traces(line_color='#dc2626', line_width=3)
            st.plotly_chart(fig1, use_container_width=True)
        
        with col2:
            # 思政关联分布
            ideology_counts = df['ideology'].value_counts()
            fig2 = px.pie(
                values=ideology_counts.values,
                names=ideology_counts.index,
                title='🇨🇳 思政关联分布',
                color_discrete_sequence=px.colors.sequential.Reds
            )
            st.plotly_chart(fig2, use_container_width=True)
        
        # 学习主题词云（模拟）
        st.markdown("### 🔥 热门学习主题")
        topics = ["图像处理", "边缘检测", "OpenCV", "机器学习", "深度学习", "计算机视觉", "算法优化", "技术创新"]
        cols = st.columns(4)
        for i, topic in enumerate(topics):
            with cols[i % 4]:
                st.markdown(f"""
                <div style='text-align: center; padding: 10px; background: linear-gradient(135deg, #fef2f2, #fff); 
                            border-radius: 10px; margin: 5px; border: 1px solid #fecaca;'>
                    <h4>{topic}</h4>
                    <p>学习次数: {np.random.randint(5, 20)}</p>
                </div>
                """, unsafe_allow_html=True)
    
    with tab3:
        st.markdown('<div class="section-title">📚 学习历史记录</div>', unsafe_allow_html=True)
        
        # 显示用户提交的学习记录
        if st.session_state.learning_records:
            st.markdown(f"### 您的学习记录 ({len(st.session_state.learning_records)}条)")
            
            # 按时间倒序排列
            sorted_records = sorted(st.session_state.learning_records, 
                                  key=lambda x: x['timestamp'], reverse=True)
            
            for i, record in enumerate(sorted_records):
                with st.container():
                    st.markdown(f"""
                    <div class='record-item'>
                        <div style='display: flex; justify-content: space-between; align-items: start;'>
                            <div style='flex: 1;'>
                                <h4>🎯 {record['topic']}</h4>
                                <p><strong>📅 日期：</strong>{record['date']} | 
                                   <strong>⏰ 时长：</strong>{record['duration']}小时 | 
                                   <strong>⭐ 评分：</strong>{'★' * record['satisfaction']}</p>
                                <p><strong>🇨🇳 思政关联：</strong>{', '.join([f'<span class="badge">{item}</span>' for item in record['ideology']])}</p>
                            </div>
                            <div style='text-align: right;'>
                                <span class='achievement-badge'>优秀记录</span>
                            </div>
                        </div>
                        <div style='margin-top: 15px;'>
                            <p><strong>💭 学习感悟：</strong>{record['reflection'][:100]}...</p>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # 查看和删除按钮
                    col1, col2, col3 = st.columns([1, 1, 1])
                    with col2:
                        if st.button("👁️ 查看详情", key=f"view_{i}", use_container_width=True):
                            st.session_state.view_record_id = i
                            st.rerun()
                    with col3:
                        if st.button("🗑️ 删除", key=f"delete_{i}", use_container_width=True):
                            delete_record(i)
                    
                    st.markdown("---")
        else:
            st.info("📝 您还没有任何学习记录，请在「记录感悟」标签页中创建您的第一条学习记录！")
        
        # 筛选选项和样本数据展示（原有功能保持不变）
        st.markdown("### 示例记录")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            filter_ideology = st.multiselect("筛选思政关联", ["工匠精神", "科学态度", "创新意识", "家国情怀", "团队合作", "责任担当"])
        with col2:
            filter_type = st.multiselect("筛选学习类型", ["技术实验", "理论学习", "项目实践", "思政学习"])
        with col3:
            sort_option = st.selectbox("排序方式", ["最新记录", "学习时长", "满意度"])
        
        # 显示学习记录
        sample_data = generate_sample_data()
        display_data = sample_data[:10]  # 显示最近10条记录
        
        for i, record in enumerate(display_data):
            with st.container():
                st.markdown(f"""
                <div class='record-item'>
                    <div style='display: flex; justify-content: space-between; align-items: start;'>
                        <div>
                            <h4>🎯 {record['topic']}</h4>
                            <p><strong>📅 日期：</strong>{record['date'].strftime('%Y年%m月%d日')} | 
                               <strong>⏰ 时长：</strong>{record['duration']}小时 | 
                               <strong>⭐ 评分：</strong>{'★' * record['rating']}</p>
                            <p><strong>🇨🇳 思政关联：</strong><span class='badge'>{record['ideology']}</span></p>
                        </div>
                        <div style='text-align: right;'>
                            <span class='achievement-badge'>优秀记录</span>
                        </div>
                    </div>
                    <div style='margin-top: 15px;'>
                        <p><strong>💭 学习感悟：</strong>{record['reflection']}</p>
                    </div>
                </div>
                """, unsafe_allow_html=True)
    
    with tab4:
        st.markdown('<div class="section-title">🏆 成长成就展示</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class='footprint-card'>
                <h3>🎯 学习里程碑</h3>
                <div style='margin: 20px 0;'>
                    <div style='display: flex; justify-content: space-between; margin: 10px 0;'>
                        <span>🔮 累计学习目标</span>
                        <span style='color: var(--primary-red); font-weight: bold;'>86/100小时</span>
                    </div>
                    <div style='background: #f1f5f9; border-radius: 10px; height: 10px;'>
                        <div style='background: linear-gradient(135deg, var(--primary-red), var(--accent-red)); 
                                    height: 100%; width: 86%; border-radius: 10px;'></div>
                    </div>
                </div>
                
            </div>
            """, unsafe_allow_html=True)
            st.markdown("""
            <div style='display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 20px;'>
                    <div class='achievement-badge'>🌟 技术达人</div>
                    <div class='achievement-badge'>🎓 学习先锋</div>
                    <div class='achievement-badge'>💡 创新之星</div>
                    <div class='achievement-badge'>🇨🇳 思政标兵</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class='footprint-card'>
                <h3>📈 能力雷达图</h3>
                <div style='text-align: center; margin: 20px 0;'>
                    <p>技术能力: ⭐⭐⭐⭐⭐</p>
                    <p>创新思维: ⭐⭐⭐⭐</p>
                    <p>科学素养: ⭐⭐⭐⭐⭐</p>
                    <p>团队协作: ⭐⭐⭐⭐</p>
                    <p>责任担当: ⭐⭐⭐⭐⭐</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        # 优秀学习案例展示
        st.markdown("### 🌟 优秀学习案例")
        
        excellent_cases = [
            {
                "title": "图像处理中的工匠精神实践",
                "student": "张明",
                "description": "通过精细调整图像处理参数，实现了95%的准确率提升",
                "achievement": "校级技术竞赛一等奖"
            },
            {
                "title": "基于深度学习的创新应用",
                "student": "李华", 
                "description": "将传统算法与深度学习结合，提出创新解决方案",
                "achievement": "国家发明专利"
            },
            {
                "title": "技术报国项目实践",
                "student": "王伟",
                "description": "参与国家重点研发计划，用图像处理技术解决实际问题",
                "achievement": "优秀项目贡献奖"
            }
        ]
        
        for case in excellent_cases:
            with st.container():
                st.markdown(f"""
                <div class='record-item'>
                    <h4>🏅 {case['title']}</h4>
                    <p><strong>👤 学生：</strong>{case['student']}</p>
                    <p><strong>📝 成果描述：</strong>{case['description']}</p>
                    <p><strong>🎖️ 获得荣誉：</strong><span style='color: var(--gold); font-weight: bold;'>{case['achievement']}</span></p>
                </div>
                """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
