import Foundation
import Vision
import AppKit

guard CommandLine.arguments.count >= 2 else {
  fputs("usage: ocr_shot.swift <imagePath>\n", stderr)
  exit(2)
}
let path = CommandLine.arguments[1]
guard let img = NSImage(contentsOfFile: path),
      let tiff = img.tiffRepresentation,
      let rep = NSBitmapImageRep(data: tiff),
      let cg = rep.cgImage else {
  fputs("OCR_LOAD_FAIL\n", stderr)
  exit(1)
}
let request = VNRecognizeTextRequest()
request.recognitionLevel = .accurate
request.usesLanguageCorrection = false
let handler = VNImageRequestHandler(cgImage: cg, options: [:])
do {
  try handler.perform([request])
} catch {
  fputs("OCR_PERFORM_FAIL \(error)\n", stderr)
  exit(1)
}
let texts = (request.results ?? []).compactMap { $0.topCandidates(1).first?.string }
print(texts.joined(separator: "\n"))
