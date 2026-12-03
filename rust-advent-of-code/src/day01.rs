use std::fs;
use std::collections::HashMap;

pub fn run() {
  let input = fs::read_to_string("inputs/day01.txt")
  .expect("Count not read input");

  let part1 = part1(&input);
  // let part2 = part2(&input);

  println!("Day 1");
  println!("Part 1: {}", part1);
  //println!("Part 2: {}", part2);
}

fn part1(input: &str) -> i64 {
  let mut counts: HashMap<i64, i64> = HashMap::new();
  for line in input.lines() {
    let number: i64 = line.trim().parse().unwrap();
    *counts.entry(number).or_insert(0) += 1;
  }

  let mut ranked: Vec<(i64, i64)> = counts.into_iter().collect();

  ranked.sort_by(|a, b| b.1.cmp(&a.1));

  ranked.iter().take(3).map(|(id, _frequency)|id).product()
}