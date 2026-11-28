use std::collections::HashSet;

struct Solution;

impl Solution {
    pub fn num_islands(grid: Vec<Vec<char>>) -> i32 {
        let mut c = 0;
        let mut seen: HashSet<(i32, i32)> = HashSet::new();

        fn dfs(
            row: i32,
            col: i32,
            grid: &Vec<Vec<char>>,
            seen: &mut HashSet<(i32, i32)>,
        ) {
            if row < 0 || row >= grid.len() as i32 || col < 0 || col >= grid[row as usize].len() as i32
            {return;}

            if seen.contains(&(row, col)) || grid[row as usize][col as usize] == '0'
            {return;}

            seen.insert((row, col));

            dfs(row, col + 1, grid, seen);
            dfs(row, col - 1, grid, seen);
            dfs(row + 1, col, grid, seen);
            dfs(row - 1, col, grid, seen);
        }

        for row in 0..grid.len() {
            for col in 0..grid[row].len() {
                if !seen.contains(&(row as i32, col as i32)) && grid[row][col] == '1' {
                    c += 1;
                    dfs(row as i32, col as i32, &grid, &mut seen);
                }
            }
        }

        c
    }
}

fn main() {
    let grid = vec![
        vec!['1', '1', '1', '1', '0'],
        vec!['1', '1', '0', '1', '0'],
        vec!['1', '1', '0', '0', '0'],
        vec!['0', '0', '0', '0', '0'],
    ];

    let res = Solution::num_islands(grid);
    println!("{}", res);
}
