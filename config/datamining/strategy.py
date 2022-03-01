##
# How to process data when finding trading points
# Dynamic Trail 'dtrail'
# Fixed Trail 'ftrail'
# ['ftrail', 'dtrail']
# @var=list
##
DIGEST_TRAIL_TYPE = ['dtrail', 'ftrail']

##
# Start analyzing data after starting idx to have enough data for indicators calculation
# @var=int
##
START_IDX_TO_COMPUTE_INDICATORS = 100

##
# Threashold to tag a trade point as trailing
# @var=int
##
PERCENT_TH_FOR_TRAILING = 3.5
