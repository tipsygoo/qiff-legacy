# #
# Features to include in trails dataset to fit model
# var=list
# #
ADD_TO_TRAILS = ['nTRANGE', 'nMOM', 'nMOM STD', 'nMOM MEAN']

# #
# Trails to include in features dataset to fit model
# var=list
# #
ADD_TO_FEATURES = ['nMACD']

# #
# Remove trails stored in dataset but not needed to fit model
# var=list
# #
TRAILS_TO_REMOVE = []

# #
# Remove features stored in dataset but not needed to fit model
# var=list
# #
FEATURES_TO_REMOVE = ['nTRENDMODE', 'DOJI', 'SHORTLINE', 'CLOSINGMARUBOZU', 'BELTHOLD', 'SPINNINGTOP', 'MARUBOZU', 'LONGLEGGEDDOJI']

# #
# If true reduces all trail types to only one type of trail
# var=bool
# #
REDUCE_TRAILS = True

# #
# Reduce dataset classes by changing the name of these classes
# var=list
# #
TRAILS_CLASSES_REDUCE_TO_REJECT = []

# #
# Remove dataset classes by removing this classes from it
# var=list
# #
TRAILS_CLASSES_TO_REMOVE = ['buy-loss', 'flat', 'sell', 'sell-loss']

# #
# Reduce dataset classes by changing the name of these classes
# var=list
# #
FEATURES_CLASSES_REDUCE_TO_REJECT = []

# #
# Remove dataset classes by removing this classes from it
# var=list
# #
FEATURES_CLASSES_TO_REMOVE = []

# #
# Percent to split train and test sets
# var=float
# #
TRAIN_TEST_SPLIT = 0.2

# #
# Random Forest Classifier Hyperparams for trade model
# var=dict
# #
RFC_TRADE_HPARAMS = {'n_estimators':300, 'max_depth':25, 'max_features':17, 'random_state':32}

# #
# Random Forest Classifier Hyperparams for trail model
# var=dict
# #
RFC_TRAIL_HPARAMS = {'n_estimators':300, 'max_depth':20, 'max_features': 'sqrt', 'random_state':32}
