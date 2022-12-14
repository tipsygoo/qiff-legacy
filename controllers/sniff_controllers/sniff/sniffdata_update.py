def sweepframe(sniffData, frame):
    """
    Assign sweep-frame position to sniff data.

    Parameters
    ----------
        sniffData (dict): sniff information.
        frame (int): frame number.
    """
    sniffData['sweep_frame'] = frame
