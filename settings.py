<<<<<<< HEAD
def get_group_settings(seed):
    maximum_pack_weight = 5 + (seed % 4)
    points_per_infant = 2 + (seed % 3)
    points_per_senior = 1 + (seed % 4)
    points_per_pwd = 2 + (seed % 2)
    points_if_house_damaged = 4 + (seed % 5)

=======
def get_group_settings(seed):
    maximum_pack_weight = 5 + (seed % 4)
    points_per_infant = 2 + (seed % 3)
    points_per_senior = 1 + (seed % 4)
    points_per_pwd = 2 + (seed % 2)
    points_if_house_damaged = 4 + (seed % 5)

>>>>>>> 68df00bf9ae00500d3ffc031eced065bb1fcb043
    return [maximum_pack_weight, points_per_infant, points_per_senior, points_per_pwd, points_if_house_damaged]