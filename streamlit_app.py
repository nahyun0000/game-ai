import streamlit as st

st.set_page_config(page_title="BTS", layout="wide")
st.title("BTS — 방탄소년단")

st.markdown("""
방탄소년단은 2013년 데뷔한 글로벌 K-POP 그룹으로, 강력한 음악, 감성적인 메시지, 뛰어난 퍼포먼스로 전 세계 팬들에게 사랑받고 있습니다.
""")

if 'selected_member' not in st.session_state:
    st.session_state.selected_member = None

members = {
    'RM': {
        'role': '리더 / 메인래퍼',
        'bio': '방탄소년단의 리더이자 중심적인 작사·작곡 인물로, 깊이 있는 가사와 카리스마 있는 무대 매력으로 팬들에게 사랑받고 있습니다.',
        'debut': '2013-06-13',
        'specialties': ['작사', '작곡', '리더십'],
        'song': 'DNA',
        'image': 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=500&q=80',
        'social': 'https://ibighit.com/bts/'
    },
    'Jin': {
        'role': '서브보컬',
        'bio': '차분하고 따뜻한 보컬과 비주얼로 유명한 멤버로, 안정감 있는 분위기를 선사합니다.',
        'debut': '2013-06-13',
        'specialties': ['보컬', '비주얼', '예능'],
        'song': 'Epiphany',
        'image': 'https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?auto=format&fit=crop&w=500&q=80',
        'social': 'https://ibighit.com/bts/'
    },
    'Suga': {
        'role': '메인래퍼',
        'bio': '세련된 랩과 진솔한 메시지로 팬들에게 깊은 인상을 남깁니다.',
        'debut': '2013-06-13',
        'specialties': ['랩', '작곡', '시대적 감성'],
        'song': 'Daechwita',
        'image': 'https://images.unsplash.com/photo-1504593811423-6dd665756598?auto=format&fit=crop&w=500&q=80',
        'social': 'https://ibighit.com/bts/'
    },
    'J-Hope': {
        'role': '메인댄서 / 서브래퍼',
        'bio': '에너지 넘치는 퍼포먼스와 밝은 에너지로 무대를 화끈하게 이끌어갑니다.',
        'debut': '2013-06-13',
        'specialties': ['댄스', '랩', '퍼포먼스'],
        'song': 'MIC Drop',
        'image': 'https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?auto=format&fit=crop&w=500&q=80',
        'social': 'https://ibighit.com/bts/'
    },
    'Jimin': {
        'role': '메인댄서 / 서브보컬',
        'bio': '부드럽고 섬세한 보컬과 탁월한 안무로 사랑받는 멤버입니다.',
        'debut': '2013-06-13',
        'specialties': ['댄스', '보컬', '감성'],
        'song': 'Filter',
        'image': 'https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=500&q=80',
        'social': 'https://ibighit.com/bts/'
    },
    'V': {
        'role': '서브보컬',
        'bio': '독특한 음색과 무드 있는 분위기로 많은 팬의 마음을 사로잡습니다.',
        'debut': '2013-06-13',
        'specialties': ['보컬', '연기', '독특한 매력'],
        'song': 'Sweet Night',
        'image': 'https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?auto=format&fit=crop&w=500&q=80',
        'social': 'https://ibighit.com/bts/'
    },
    'Jungkook': {
        'role': '메인보컬 / 메인댄서',
        'bio': '압도적인 보컬과 춤 실력을 갖춘 막내이자 중심 멤버로, 글로벌 팬층을 이끄고 있습니다.',
        'debut': '2013-06-13',
        'specialties': ['보컬', '댄스', '다재다능'],
        'song': 'Euphoria',
        'image': 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=500&q=80',
        'social': 'https://ibighit.com/bts/'
    }
}

col_left, col_right = st.columns([1, 2])

with col_left:
    st.header('멤버 소개')
    for name in members:
        if st.button(name, key=f'btn_{name}'):
            st.session_state.selected_member = name

with col_right:
    sel = st.session_state.selected_member
    if sel is None:
        st.info('왼쪽 버튼에서 멤버를 선택하면 사진과 대표곡을 볼 수 있습니다.')
        st.write('BTS는 사랑, 성장, 자아 찾기를 담은 음악으로 전 세계 팬들에게 큰 감동을 주고 있습니다.')
    else:
        info = members[sel]
        st.image(info['image'], width=260)
        st.subheader(sel)
        st.write('**역할:**', info['role'])
        st.write('**데뷔:**', info['debut'])
        st.write('**대표곡:**', info['song'])
        st.write('**특기:**', ', '.join(info['specialties']))
        st.write('**소개:**')
        st.write(info['bio'])
        st.markdown(f"[공식 페이지]({info['social']})")
