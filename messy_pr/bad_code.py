def process_data(data):
    res = []
    for i in range(len(data)):
        for j in range(len(data)):
            if data[i] > 10:
                res.append(data[i] * data[j])
            else:
                res.append(data[i] + data[j])
    return res


def process_data_v2(data):
    # duplicate logic
    result = []
    for i in data:
        for j in data:
            if i > 10:
                result.append(i * j)
            else:
                result.append(i + j)
    return result


def handler(d):
    # no validation
    return process_data(d)