class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        vector<vector<bool>> row(9, vector<bool>(9)); 
        vector<vector<bool>> col(9, vector<bool>(9));
        vector<vector<bool>> blocks(9, vector<bool>(9));

        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                if (board[r][c] == '.') continue; 
                int digit = board[r][c] - '1'; //0 indexed
                int boxIdx = (r / 3) * 3 + c / 3; //0 - 8 for the boxes
                if (row[r][digit] || col[c][digit] || blocks[boxIdx][digit]) return false; 
                row[r][digit] = col[c][digit] = blocks[boxIdx][digit] = true; 
            }
        }
        return true; 
    }
};
