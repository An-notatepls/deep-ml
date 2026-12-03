def scores(movies, taste):
    result = []

    for i in range(len(movies)):
        score = 0

        for j in range(len(taste)):
            score += movies[i][j] * taste[j]

        result.append(score)

    return result
