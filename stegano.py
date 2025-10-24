from PIL import Image
import sys

def text_to_binary(text):
    return ''.join(format(ord(char), '08b') for char in text)

def binary_to_text(binary_data):
    try:
        binary_values = [binary_data[i:i+8] for i in range(0,len(binary_data),8)]
        text = ''.join(chr(int(value, 2)) for value in binary_values)
        return text
    except Exception as e:
        print(f"[ERROR] Failed during binary to text conversion: {e}")
        return None

def hide_message(image_path, message_to_hide):
    try:
        image = Image.open(image_path,'r')
    except FileNotFoundError:
        print(f"[ERROR] Image file not found at : {image_path}")
        return
    except Exception as e:
        print(f"[ERROR] Could not open image: {e}")
        return
    
    new_image = image.convert('RGB')

    widht,height = image.size

    pixels = new_image.load()

    message = message_to_hide + 'STOP'
    binary_message = text_to_binary(message)

    message_lenght = len(binary_message)

    if message_lenght > (widht*height):
        print("[ERROR] The image is too small to hold the message")
        return
    
    #Iterate over pixels and hide bits
    data_index = 0
    for y in range(height):
        for x in range(widht):
            # (R, G, B) values for the current pixel
            r,g,b = pixels[x,y]
            # If we still have bits of our message left to hide...
            if data_index < message_lenght:
                # --- The LSB Magic ---
                # Get the binary value of the Red pixel (e.g., 10101011)
                red_binary = bin(r)[2:].zfill(8)
                #Replace the LAST bit iwth our message bit 
                new_red_binary = red_binary[:-1] + binary_message[data_index]
                #Convert the new binary back to an integer
                new_r = int(new_red_binary,2)
                #Save the new pixel back to the image
                pixels[x,y] = (new_r,g,b)
                data_index+=1
            else:
                # Message is fully hidden stop loop
                break
        if data_index >= message_lenght:
            break
    out_path = 'hidden_'+ image_path
    new_image.save(out_path,'PNG')
    print(f"\n[SUCCESS] Message hidden successfully!")
    print(f"  New image saved as: {out_path}") 

def extract_message(image_path):
    try:
        image = Image.open(image_path, 'r')
    except FileNotFoundError:
        print(f"[ERROR] Image file not found at: {image_path}")
        return
    except Exception as e:
        print(f"[ERROR] Could not open image: {e}")
        return
    image_rgb = image.convert('RGB')
    pixels = image_rgb.load()
    width, height = image.size

    hidden_bits = ""
    stop_signal = "STOP"
    
    # Convert stop signal to binary to check for it
    stop_signal_binary = text_to_binary(stop_signal)

    for y in range(height):
        for x in range(width):
            
            r, g, b = pixels[x, y]
            
            # Read the LSB from the Red channel
            # 1. Convert Red value (e.g., 255) to binary (e.g., 11111111)
            # 2. Get the last bit ([-1])
            lsb = bin(r)[-1]
            hidden_bits += lsb
            
            # Check if the last 32 bits (4 chars * 8 bits)
            # match our "STOP" signal
            if hidden_bits.endswith(stop_signal_binary):
                
                # Found the stop signal.
                # Remove the signal itself from the message
                message = binary_to_text(hidden_bits[:-len(stop_signal_binary)])
                
                print(f"\n[!!!] HIDDEN MESSAGE FOUND [!!!]")
                print(f"  Message: {message}")
                return
    
    print("[-] No hidden message (or stop signal) found in this image.")

# --- Main Program Execution ---
if __name__ == "__main__":
    
    print("--- Image Steganography Tool (LSB) ---")
    
    try:
        choice = input("Do you want to (H)ide or (E)xtract a message? [H/E]: ").upper()
        
        if choice == 'H':
            image_file = input("Enter the path to the input PNG image: ").strip()
            message_text = input("Enter the secret message to hide: ")
            
            if not image_file or not message_text:
                print("[ERROR] Both image path and message are required.")
            else:
                hide_message(image_file, message_text)
                
        elif choice == 'E':
            image_file = input("Enter the path to the image to scan: ").strip()
            
            if not image_file:
                print("[ERROR] Image path is required.")
            else:
                extract_message(image_file)
                
        else:
            print("[ERROR] Invalid choice. Please enter 'H' or 'E'.")
            
    except KeyboardInterrupt:
        print("\n[!] User interrupted. Exiting.")
    
    print("\n--- Program Finished ---")




