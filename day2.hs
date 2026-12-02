import System.IO
import Control.Monad
import Data.List

posOffset :: Char -> Int
posOffset ch = 
    case ch of 
        'r' -> 0
        'o' -> 1
        'y' -> 2
        'g' -> 3
        'b' -> 4
        'v' -> 5

countDist :: String -> Int
countDist [] = 0
countDist (_ : []) = 0
countDist (ch1 : ch2 : s) = 
    let 
        dist = posOffset ch2 - posOffset ch1
    in
        if dist > 0  
            then dist + countDist ([ch2] ++ s)
            else 6 + dist + countDist ([ch2]++ s)


main :: IO()
main = do
    input <- readFile "day2input.txt"
    putStrLn ("Task 1: " ++ show (countDist (['r'] ++ input)))
    putStrLn ("Task 2: " ++ show (((length input)-5) * 6 + 5 * 5))