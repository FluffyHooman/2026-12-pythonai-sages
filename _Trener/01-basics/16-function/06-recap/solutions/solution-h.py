def blood_pressure(systolic, diastolic):
    if systolic < 120 and diastolic < 80:
        result = STATUS_NORMAL
    elif 120 <= systolic <= 129 and diastolic < 80:
        result = STATUS_ELEVATED
    elif 130 <= systolic <= 139 or 80 <= diastolic <= 89:
        result = STATUS_HYPERTENSION_STAGE_1
    elif 140 <= systolic or 90 <= diastolic:
        result = STATUS_HYPERTENSION_STAGE_2
    if 180 < systolic or 120 < diastolic:
        result = STATUS_HYPERTENSIVE_CRISIS
    return result


# %% Alternatively
def blood_pressure(systolic, diastolic):
    NORMAL = systolic < 120 and diastolic < 80
    ELEVATED = 120 <= systolic <= 129 and diastolic < 80
    STAGE1 = 130 <= systolic <= 139 or 80 <= diastolic <= 89
    STAGE2 = systolic >= 140 or diastolic >= 90
    CRISIS = systolic > 180 or diastolic > 120
    if NORMAL:
        result = STATUS_NORMAL
    elif ELEVATED:
        result = STATUS_ELEVATED
    elif STAGE1:
        result = STATUS_HYPERTENSION_STAGE_1
    elif STAGE2:
        result = STATUS_HYPERTENSION_STAGE_2
    if CRISIS:
        result = STATUS_HYPERTENSIVE_CRISIS
    return result