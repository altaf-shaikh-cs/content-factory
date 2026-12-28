// Prints the text macOS can read in each picture. The builder hands it a first slide shrunk to phone width.
// read-phone fast|accurate <png>
import AppKit
import Vision

let careful = CommandLine.arguments[1] == "accurate"
for path in CommandLine.arguments.dropFirst(2) {
  guard let image = NSImage(contentsOfFile: path)?.cgImage(forProposedRect: nil, context: nil, hints: nil) else { exit(2) }
  let request = VNRecognizeTextRequest()
  request.recognitionLevel = careful ? .accurate : .fast
  request.usesLanguageCorrection = false
  request.recognitionLanguages = ["en-US"]
  do { try VNImageRequestHandler(cgImage: image).perform([request]) } catch { exit(3) }
  for line in request.results ?? [] { print(line.topCandidates(1)[0].string) }
}
