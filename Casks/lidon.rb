cask "lidon" do
  version "1.0.0,100"
  sha256 "f9028a8799cc4d52b0de76ad3a5b0c53a1b8b22f1b5e7c4be4f03d23ea94e838"

  url "https://github.com/ultimatevegance/lidon/releases/download/v#{version.csv.first}/LidOn-#{version.csv.first}-#{version.csv.second}-universal.zip"
  name "LidOn"
  desc "Menu bar utility to prevent sleep with the lid closed"
  homepage "https://ultimatevegance.github.io/lidon/"

  depends_on macos: :sonoma

  app "LidOn.app"

  zap trash: "~/Library/Preferences/com.lidon.macos.plist"
end
