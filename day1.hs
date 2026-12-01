import System.IO
import Control.Monad
import Data.List

getFirstThreeProd :: [Int] -> Int
getFirstThreeProd (x1:x2:x3:xs) = x1*x2*x3

main = do
    handle <- openFile "day1input.txt" ReadMode
    contents <- hGetContents handle
    let nums = words contents
        numList = map read nums
        sortedNumList::[Int] = map head (sortOn length (group (sort numList)))
    putStrLn ("Task 1: " ++ show (getFirstThreeProd (reverse sortedNumList)))
    putStrLn ("Task 2: " ++ show (getFirstThreeProd sortedNumList))