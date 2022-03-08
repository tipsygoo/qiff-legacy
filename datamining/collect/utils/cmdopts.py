import sys, getopt


def usage():
    print('[-h | --help][-d <duration in hours> | --duration=<duration in hours>]')

def parseOptions(argv):
    options = {'hours': 24}

    try:
        opts, _ = getopt.getopt(argv, 'hd:', ['help','duration='])

    except getopt.GetoptError as err:
        print(err)
        usage()
        sys.exit(2)

    for o, a in opts:
        if o in ('-h', '--help'):
            usage()
            sys.exit(2)

        elif o in ('-d', '--duration'):
            try:
                hours = int(a)
                options['hours'] = hours

            except:
                print('Duration has to be an integer')
                sys.exit(2)

    return options
