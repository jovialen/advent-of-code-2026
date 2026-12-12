transform :: Char -> Integer
transform 'r' = 0
transform 'o' = 1
transform 'y' = 2
transform 'g' = 3
transform 'b' = 4
transform 'v' = 5

distance :: Char -> Char -> Integer
distance a b
  | a == b    = 6
  | otherwise = (transform b - transform a) `mod` 6

pathLength :: Char -> String -> Integer
pathLength s "" = 0
pathLength s (x:xs) = distance s x + pathLength x xs

main :: IO()
main = print (pathLength 'r' "vvvvvv")