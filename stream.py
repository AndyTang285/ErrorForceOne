from djitellopy import Tello
import cv2

# Initialize the Tello object 
tello = Tello()

# Establish the UDP connection (Port 8889)
tello.connect()

# Print battery life to verify connection 
print(f"Battery Life: {tello.get_battery()}%")

# Turn on the video stream (Port 11111)
tello.streamon()

# Start the video capture loop
while True: 
    # Grab the current frame from the drone
    img = tello.get_frame_read().frame
    
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    # Resize the window so it doesn't take up over your whole screen
    img = cv2.resize(img, (720, 480))
    
    # Display the frame in a window named "Tello Stream"
    cv2.imshow("Tello Stream", img)
    
    # Press "q" on keyboard to break the loop and close the window 
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Clean up resources when you exit 
tello.streamoff()
cv2.destroyAllWindows()