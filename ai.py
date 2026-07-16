import chess
import random

PIECE_VALUES = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOK: 5,
    chess.QUEEN: 9,
    chess.KING: 0
}

def evaluate_board(board: chess.Board) -> float:
    # Simple material evaluation (white positive)
    eval = 0.0
    for piece_type in PIECE_VALUES:
        eval += PIECE_VALUES[piece_type] * (len(board.pieces(piece_type, chess.WHITE)) - len(board.pieces(piece_type, chess.BLACK)))
    return eval

def minimax(board: chess.Board, depth: int, alpha: float, beta: float, is_maximizing: bool) -> float:
    if depth == 0 or board.is_game_over():
        return evaluate_board(board)

    if is_maximizing:
        max_eval = -1e9
        for move in board.legal_moves:
            board.push(move)
            eval = minimax(board, depth-1, alpha, beta, False)
            board.pop()
            if eval > max_eval:
                max_eval = eval
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = 1e9
        for move in board.legal_moves:
            board.push(move)
            eval = minimax(board, depth-1, alpha, beta, True)
            board.pop()
            if eval < min_eval:
                min_eval = eval
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval

def select_move(board: chess.Board, depth: int) -> chess.Move | None:
    if board.is_game_over():
        return None

    best_moves = []
    best_eval = -1e9 if board.turn == chess.WHITE else 1e9

    for move in board.legal_moves:
        board.push(move)
        eval = minimax(board, depth-1, -1e9, 1e9, not board.turn)
        board.pop()

        if board.turn == chess.WHITE:
            # we just simulated a White move, so higher eval is better for White
            if eval > best_eval:
                best_eval = eval
                best_moves = [move]
            elif eval == best_eval:
                best_moves.append(move)
        else:
            # Black to move: lower eval is better for Black
            if eval < best_eval:
                best_eval = eval
                best_moves = [move]
            elif eval == best_eval:
                best_moves.append(move)

    if not best_moves:
        return None
    return random.choice(best_moves)
