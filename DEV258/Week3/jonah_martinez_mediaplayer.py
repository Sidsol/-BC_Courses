# Assignment: Implement Media Player
# Class: DEV 258
# Date: 10/21/2025
# Author: Jonah Martinez
# Program to simulate a Media player that maintains and plays a list of MediaTracks.

from jonah_martinez_myqueue import Queue
import time  # use sleep method of this module to simulate playing of a track


# Class to represent a media track
class MediaTrack:
    def __init__(self, title="", length=0):
        self.title = title
        self.length = length

    def __str__(self):
        return self.title + "(" + str(self.length) + ")"


# Complete the definition for MediaPlayer class
class MediaPlayer:
    def __init__(self):
        self.__mediaQueue = Queue()

    def addTrack(self, newTrack):
        """Add track to Media queue"""

        # Queue class' enqueue method
        self.__mediaQueue.enqueue(newTrack)

    def __str__(self):
        # Uses the queues built in string method
        return str(self.__mediaQueue)

    @property
    def count(self):
        """A read-only property that returns the number of tracks in the Media queue"""
        # Uses the Queue class' size method
        return self.__mediaQueue.size()

    def play(self):
        """Plays all tracks in the queue in order"""
        if self.__mediaQueue.isEmpty():
            print("No tracks to play")
            return

        # Play each track in the queue till empty
        while not self.__mediaQueue.isEmpty():
            track = self.__mediaQueue.dequeue()
            print(f'Playin "{track.title}" ...')

            for second in range(1, track.length + 1):
                # Wait for 1 second
                time.sleep(1)
                print(f"\t{second} of {track.length} secs")

    def __removeFromQueue(self, track):
        """Private helper method that removes a track from the queue and returns all other tracks"""
        tempQueue = Queue()
        found = False

        # Loop through the queue to find the target track
        while not self.__mediaQueue.isEmpty():
            current = self.__mediaQueue.dequeue()
            if current == track:
                found = True
            else:
                tempQueue.enqueue(current)

        # If track not found, restore queue and raise exception
        if not found:
            while not tempQueue.isEmpty():
                self.__mediaQueue.enqueue(tempQueue.dequeue())
            raise ValueError(f"Given track is not in the queue")

        return tempQueue

    def bringToFront(self, track):
        """Brings track to the front of the queue"""
        tempQueue = self.__removeFromQueue(track)

        # Add track to front of the original queue
        self.__mediaQueue.enqueue(track)

        # Restore the rest of the tracks in order
        while not tempQueue.isEmpty():
            self.__mediaQueue.enqueue(tempQueue.dequeue())

    def removeTrack(self, trackToRemove):
        """Removes a track from the queue"""
        tempQueue = self.__removeFromQueue(trackToRemove)

        # Restore the rest of the tracks in order (without the removed track)
        while not tempQueue.isEmpty():
            self.__mediaQueue.enqueue(tempQueue.dequeue())

    def peek(self):
        """Return the top value of the queue"""
        return self.__mediaQueue.peek()


def main():
    myPlayer = MediaPlayer()

    tracks = [
        MediaTrack("The winner takes it all", 3),
        MediaTrack("Yesterday", 4),
        MediaTrack("Money! Money! Money!", 8),
        MediaTrack("Circle in the sand", 2),
    ]

    for tr in tracks:
        myPlayer.addTrack(tr)

    print(f"Current list with {myPlayer.count} tracks")
    print(myPlayer)
    myPlayer.removeTrack(tracks[2])

    print(f"\nAfter removing {tracks[2]} from the player..")
    print(myPlayer)

    try:
        print(f"\nTrying to remove '{tracks[2]}' again ...")
        myPlayer.removeTrack(tracks[2])
    except Exception as e:
        print("Error encountered: " + str(e))

    try:
        print(f"\nTrying to bring '{tracks[2]}' to front ...")
        myPlayer.bringToFront(tracks[2])
    except Exception as e:
        print("Error encountered: " + str(e))
    print(f"\nTrying to bring '{tracks[3]}' to front ...")
    myPlayer.bringToFront(tracks[3])
    print(f"Front of the list: {myPlayer.peek()}")

    print("\nPlaying the list....")
    myPlayer.play()

    print(f"Playing again ...")
    myPlayer.play()


if __name__ == "__main__":
    main()
