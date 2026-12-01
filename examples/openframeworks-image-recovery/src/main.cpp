#include "ofImage.h"
#include <iostream>

int main(int argc, char* argv[]) {
    if (argc != 3) {
        std::cerr << "Usage: MagicHourMedia <input-image> <output-image>\n";
        return 2;
    }

    ofPixels pixels;
    if (!ofLoadImage(pixels, of::filesystem::path(argv[1])) || !pixels.isAllocated()) {
        std::cerr << "openFrameworks could not read the recovered image\n";
        return 1;
    }
    if (!ofSaveImage(pixels, of::filesystem::path(argv[2]))) {
        std::cerr << "openFrameworks could not save the image\n";
        return 1;
    }

    std::cout << "OPENFRAMEWORKS_PNG " << pixels.getWidth() << "x" << pixels.getHeight() << "\n";
    return 0;
}
