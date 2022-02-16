from utilities.helpers import Helper
from unpackfunctions import Unpack

class Relationship(object):

  def Digest(ref, support, condition):

    refN, refVal = Unpack.RefTuple(ref)

    highN, highVal, lowN, lowVal = Unpack.SupportTuple(support)

    if refN > highN: 

      if refVal >= highVal:
        
        return ('RefN>SupN', 'refVal>SupVal', condition)

      elif refVal < highVal:

        return ('RefN>SupN', 'refVal<SupVal', condition)

    elif refN == highN: 

      if refVal >= highVal:
        
        return ('RefN=SupN', 'refVal>SupVal', condition)

      elif refVal < highVal:
        
        return ('RefN=SupN', 'refVal<SupVal', condition)

    elif refN < highN: 

      if refVal >= highVal:

        return ('RefN<SupN', 'refVal>SupVal', condition)

      elif refVal < highVal:

        return ('RefN<SupN', 'refVal<SupVal', condition)

  def WithTwoSupports(ref, support):

    highN, highVal, lowN, lowVal = Unpack.SupportTuple(support)

    if highVal > lowVal:

      if ref:

        relationship = Relationship.Digest(ref, support, 'High>Low')

        return relationship

      else:

        return ('undefinedREF', 'undefinedREF', 'High>Low')

    elif highVal < lowVal:

      if ref:

        relationship = Relationship.Digest(ref, support, 'High<Low')

        return relationship

      else:

        return ('undefinedREF', 'undefinedREF', 'High<Low')

    elif highVal == lowVal:

      if ref:

        relationship = Relationship.Digest(ref, support, 'High=Low')

        return relationship

      else:

        return ('undefinedREF', 'undefinedREF', 'High=Low')

  def WithOneSupport(ref, support):

    if ref:

      relationship = Relationship.Digest(ref, support, 'HighOnly')

      return relationship

    else:

      return ('undefinedREF', 'undefinedREF', 'HighOnly')

  def Understand(ref = [], support = []):
    
    ref = Helper.RemoveNotDefinedValues(ref)

    support = Helper.RemoveNotDefinedValues(support)

    if support:

      if len(support) == 2:

        relationship = Relationship.WithTwoSupports(ref, support)

        return relationship
          
      elif len(support) == 1:

        relationship = Relationship.WithOneSupport(ref, support)

        return relationship

    else:
      
      return ('NoSupport', 'NoSupport', 'NoSupport')

