from datetime import datetime as dt

from text import Text
from helpers import Stamp
from jsonobjects import JsonObjects

##
# Threshold in days to keep an asset blacklisted
# @var=int
##
daysThreshold = 180

##
# Markets blacklisted permanently
# @var=list
##
permanentBlkList = [
                    'BUSDUSDT',
                    'TUSDUSDT', 'TUSDBUSD',
                    'USDCUSDT', 'USDCBUSD',
                    'PAXUSDT', 'PAXBUSD',
                    'GBPUSDT', 'GBPBUSD',
                    'EURUSDT', 'EURBUSD',
                    'AUDUSDT', 'AUDBUSD',

                    'COCOSBNB', 'COCOSUSDT',

                    'ADADOWNUSDT', 'ADAUPUSDT',
                    'BNBDOWNUSDT', 'BNBUPUSDT',
                    'BTCDOWNUSDT', 'BTCUPUSDT',
                    'DOTDOWNUSDT', 'DOTUPUSDT',
                    'EOSDOWNUSDT', 'EOSUPUSDT',
                    'ETHDOWNUSDT', 'ETHUPUSDT',
                    'FILDOWNUSDT', 'FILUPUSDT',
                    'LTCDOWNUSDT', 'LTCUPUSDT',
                    'SXPDOWNUSDT', 'SXPUPUSDT',
                    'TRXDOWNUSDT', 'TRXUPUSDT',
                    'UNIDOWNUSDT', 'UNIUPUSDT',
                    'XLMDOWNUSDT', 'XLMUPUSDT',
                    'XRPDOWNUSDT', 'XRPUPUSDT',
                    'XTZDOWNUSDT', 'XTZUPUSDT',
                    'YFIDOWNUSDT', 'YFIUPUSDT',
                    'AAVEDOWNUSDT', 'AAVEUPUSDT',
                    'LINKDOWNUSDT', 'LINKUPUSDT',
                    'SUSHIDOWNUSDT', 'SUSHIUPUSDT',
                    '1INCHDOWNUSDT', '1INCHUPUSDT',

                    'XRPBNB', 'XRPUSDT', 'XRPBTC', 'XRPETH',
                    'TRXBNB', 'TRXUSDT', 'TRXBTC', 'TRXETH',
                    'JSTBNB', 'JSTUSDT', 'JSTBTC', 'JSTETH',
                    'DOGEBNB', 'DOGEUSDT', 'DOGEBTC', 'DOGEETH',
                    'SHIBBNB', 'SHIBUSDT', 'SHIBBTC', 'SHIBETH',
                    'RUNEBNB', 'RUNEUSDT', 'RUNEBTC', 'RUNEETH',

                    'ADABNB', 'ADAUSDT', 'ADABTC', 'ADAETH',         # ASSETS IN LENDING
                    'EOSBNB', 'EOSUSDT', 'EOSBTC', 'EOSETH',
                    'LTCBNB', 'LTCUSDT', 'LTCBTC', 'LTCETH',
                    'NEOBNB', 'NEOUSDT', 'NEOBTC', 'NEOETH',
                    'ONTBNB', 'ONTUSDT', 'ONTBTC', 'ONTETH',
                    'VETBNB', 'VETUSDT', 'VETBTC', 'VETETH',
                    'XLMBNB', 'XLMUSDT', 'XLMBTC', 'XLMETH',
                    'DASHBNB', 'DASHUSDT', 'DASHBTC', 'DASHETH',

                    'ETHBNB', 'ETHUSDT', 'ETHBTC',
                    'BETHETH'
                   ]

temporaryWhtList = []


class BlackList(object):

  # def Read(getObject = False):

  #   jsonObject = JsonObjects.Load('blk')

  #   blkMarkets = []

  #   if jsonObject['blk']['assets']:

  #     totalAssets = len(jsonObject['blk']['assets'])

  #     for i in range(0, totalAssets):

  #       blkMarkets.append(jsonObject['blk']['assets'][i]['pair'])  

  #   if not getObject:

  #     return blkMarkets

  #   return blkMarkets, jsonObject['blk']

  def Read():

    jsonObject = JsonObjects.Load('blk')

    blkMarkets = []

    if jsonObject['blk']['assets']:

      totalAssets = len(jsonObject['blk']['assets'])

      for i in range(0, totalAssets):

        blkMarkets.append(jsonObject['blk']['assets'][i]['pair'])  

    return blkMarkets
  
  def ObjectData():

    jsonObject = JsonObjects.Load('blk')

    return jsonObject['blk']

  def RevisionTime():

    jsonObject = JsonObjects.Load('blk')
    # jsonObject = JsonObjects.Inits('blk')

    revisedTime = jsonObject['blk']['revised_at']

    return revisedTime

  def IncludePermanentBlkMarkets(blkMarkets):

    if permanentBlkList:

      for market in permanentBlkList:

        if market not in blkMarkets:

          blkMarkets.append(market)

    return blkMarkets

  def RemoveTemporaryWhtMarkets(blkMarkets):

    if temporaryWhtList:

      for market in temporaryWhtList:

        if market in blkMarkets:

          blkMarkets.remove(market)

    return blkMarkets

  def AddNewMarket(market, age, blkObject, test = False):

    newBlkPair = {}

    newBlkPair['pair'] = market
    newBlkPair['added_on'] = Stamp.ToParse()
    newBlkPair['age_when_added'] = age

    blkObject['assets'].append(newBlkPair)
    newObject = { 'blk' : blkObject }
    
    return newObject 

  def GetCurrentAge(date_added, age_when_added):

    now = dt.today()

    addedOn = dt.strptime(date_added, '%Y-%m-%d')

    diff = now - addedOn

    currentAge = diff.days + age_when_added

    return currentAge

  def UpdateAge(blkObjects):
    
    for blkObjdic in blkObjects['assets']:

      currentAge = BlackList.GetCurrentAge(blkObjdic['added_on'], blkObjdic['age_when_added'])
        
      blkObjdic['current_age'] = currentAge

    return blkObjects


class WhiteList(object):
      
  def Read():

    jsonObject = JsonObjects.Load('wht')
    # jsonObject = JsonObjects.Inits('wht')

    whtMarkets = jsonObject['wht']
  
    return whtMarkets

  def AddNewMarket(market, whtMarkets, test = False):
    
    whtMarkets.append(market)

    newObject = { 'wht' : whtMarkets }
    
    return newObject


class Listings(object):

  def UpdateObjects(blkObjects, whtMarkets):

    newBlkObject = {'blk' : {'revised_at': 'NaN', 'assets' :[]}}

    newWhtObject = {'wht' : [] }

    whtUpdatedFlag = False

    for blkObjdic in blkObjects['assets']:

      if blkObjdic['current_age'] < daysThreshold:

        newBlkObject['blk']['assets'].append(blkObjdic)

      else:

        whtMarkets.append(blkObjdic['pair'])

        whtUpdatedFlag = True

    newWhtObject = { "wht" : whtMarkets }

    newBlkObject["blk"]['revised_at'] = Stamp.Create()

    return newBlkObject, newWhtObject, whtUpdatedFlag

  def Update(blkObjects, whtMarkets):

    newAgeObjects = BlackList.UpdateAge(blkObjects)

    updatedBlkList, updatedWhtList, whtUpdatedFlag = Listings.UpdateObjects(newAgeObjects, whtMarkets)

    blkSavedFlag = JsonObjects.Save(updatedBlkList, 'blk')

    if whtUpdatedFlag:

      whtSavedFlag = JsonObjects.Save(updatedWhtList, 'wht') 

    else:

      whtSavedFlag = False

    return blkSavedFlag, whtSavedFlag, whtUpdatedFlag

  def NotificationMessage(blkSavedFlag, whtSavedFlag, whtUpdatedFlag):

    if whtUpdatedFlag: 

      if blkSavedFlag and whtSavedFlag: 

        message = 'Black and White lists updated successfully'

      elif not blkSavedFlag and not whtSavedFlag:

        message = '<i>Black and White lists failed while updating, please check</i>'

      elif blkSavedFlag and not whtSavedFlag:

        message = '<i>Black list updated successfully White list failed, please check</i>'

      elif not blkSavedFlag and whtSavedFlag:

        message = '<i>White list updated successfully Black list failed, please check</i>'

    elif blkSavedFlag:

      message = 'Black list updated successfully'          

    else:

      message = '<i>Black list failed while updating, please check</i>'

    return message

  def RunUpdates():

    # blkMarkets, blkObject = BlackList.Read(getObject = True)
    blkMarkets = BlackList.Read()

    blkObject = BlackList.ObjectData()

    whtMarkets = WhiteList.Read()

    if blkMarkets:

      blkSavedFlag, whtSavedFlag, whtUpdatedFlag = Listings.Update(blkObject, whtMarkets)

      message = Listings.NotificationMessage(blkSavedFlag, whtSavedFlag, whtUpdatedFlag)

    else: 

      message = 'No items in Black List'

    return message

