#4.Write a code to get first and second best scores from the list:
Scores_list = [40, 89, 90, 89, 23, 90, 50]

Scores_list = [40, 89, 90, 89, 23, 90, 50]

# remove duplicates to avoid same max repeating
unique_scores = list(set(Scores_list))

# sort descending
unique_scores.sort(reverse=True)

# first and second best
best = unique_scores[0]
second_best = unique_scores[1]

print("Best score:", best)
print("Second best score:", second_best)



