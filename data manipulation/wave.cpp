#include <opencv2/opencv.hpp>
#include <iostream>

using namespace cv;
using namespace std;

// Simple 1-level Haar Wavelet Transform
void haarWavelet(const Mat& src, Mat& LL, Mat& LH, Mat& HL, Mat& HH) {
    int rows = src.rows / 2;
    int cols = src.cols / 2;

    LL = Mat::zeros(rows, cols, CV_32F);
    LH = Mat::zeros(rows, cols, CV_32F);
    HL = Mat::zeros(rows, cols, CV_32F);
    HH = Mat::zeros(rows, cols, CV_32F);

    for (int y = 0; y < rows; ++y) {
        for (int x = 0; x < cols; ++x) {
            float a = src.at<uchar>(2*y, 2*x);
            float b = src.at<uchar>(2*y, 2*x+1);
            float c = src.at<uchar>(2*y+1, 2*x);
            float d = src.at<uchar>(2*y+1, 2*x+1);

            LL.at<float>(y,x) = (a + b + c + d) / 4.0;
            LH.at<float>(y,x) = (a - b + c - d) / 4.0;
            HL.at<float>(y,x) = (a + b - c - d) / 4.0;
            HH.at<float>(y,x) = (a - b - c + d) / 4.0;
        }
    }
}

int main() {
    Mat image = imread("image.jpg", IMREAD_GRAYSCALE);
    if (image.empty()) {
        cerr << "Image not found!" << endl;
        return -1;
    }

    Mat LL, LH, HL, HH;
    haarWavelet(image, LL, LH, HL, HH);

    // Convert to 8-bit for display
    Mat LL_disp, LH_disp, HL_disp, HH_disp;
    LL.convertTo(LL_disp, CV_8U);
    LH.convertTo(LH_disp, CV_8U);
    HL.convertTo(HL_disp, CV_8U);
    HH.convertTo(HH_disp, CV_8U);

    imshow("LL", LL_disp);
    imshow("LH", LH_disp);
    imshow("HL", HL_disp);
    imshow("HH", HH_disp);
    waitKey(0);

    return 0;
}
