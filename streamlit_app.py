import streamlit as st

st.set_page_config(page_title="체스 AI", layout="wide")
st.title("♟️ 체스 AI — 난이도 선택")

try:
    import chess
    import chess.svg
    import streamlit.components.v1 as components
    from ai import select_move
except ModuleNotFoundError as e:
    st.error("필요한 패키지가 설치되어 있지 않습니다: {}".format(e.name))
    st.info("로컬에서 실행하려면 `pip install -r requirements.txt`를 실행하거나, 배포 환경에 `requirements.txt`를 포함한 뒤 앱을 재배포하세요.")
    st.stop()


if 'board_fen' not in st.session_state:
    st.session_state.board_fen = chess.Board().fen()
    st.session_state.move_history = []

def get_board():
    return chess.Board(st.session_state.board_fen)

def save_board(board):
    st.session_state.board_fen = board.fen()

col1, col2 = st.columns([3,1])

with col2:
    difficulty = st.selectbox('난이도', ['Easy', 'Medium', 'Hard'])
    player_color = st.selectbox('플레이어 색상', ['White', 'Black'])
    if st.button('새 게임'):
        save_board(chess.Board())
        st.session_state.move_history = []
    if st.button('되돌리기'):
        board = get_board()
        if board.move_stack:
            board.pop()
            board.pop() if board.move_stack else None
            save_board(board)

with col1:
    board = get_board()
    # AI plays black by default; if player chooses Black, AI moves first
    if player_color == 'Black' and len(board.move_stack) == 0 and not board.is_game_over():
        depth_map = {'Easy':1, 'Medium':2, 'Hard':3}
        ai_move = select_move(board, depth_map[difficulty])
        if ai_move:
            board.push(ai_move)
            save_board(board)

    svg = chess.svg.board(board=board, size=480, orientation=(not (player_color=='Black')))
    components.html(svg, height=520)

    st.write('현재 상태: ', '체크메이트' if board.is_checkmate() else '스테일메이트' if board.is_stalemate() else '진행중')

    move_input = st.text_input('수 입력 (예: e2e4 또는 Nf3)', key='move_input')
    if st.button('수 두기') and move_input:
        board = get_board()
        try:
            try:
                move = board.parse_san(move_input)
            except Exception:
                move = chess.Move.from_uci(move_input)
            if move in board.legal_moves:
                board.push(move)
                st.session_state.move_history.append(move.uci())
                save_board(board)
                # AI turn
                if not board.is_game_over():
                    depth_map = {'Easy':1, 'Medium':2, 'Hard':3}
                    ai_move = select_move(board, depth_map[difficulty])
                    if ai_move:
                        board.push(ai_move)
                        st.session_state.move_history.append(ai_move.uci())
                        save_board(board)
            else:
                st.error('합법적인 수가 아닙니다.')
        except Exception as e:
            st.error(f'수 파싱에 실패했습니다: {e}')

    with st.expander('수순'):
        st.write(st.session_state.move_history)

    if board.is_game_over():
        st.success('게임 종료: ' + board.result())
