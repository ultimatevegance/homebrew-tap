cask "lidon" do
  version "1.0.1,101"
  sha256 "7fe5dd673e450b28965c85cf3769b899d8ed4aecd4fb6eca157ed27dc5fd51c2"

  url "https://github.com/ultimatevegance/lidon/releases/download/v#{version.csv.first}/LidOn-#{version.csv.first}-#{version.csv.second}-universal.zip"
  name "LidOn"
  desc "Menu bar utility to prevent sleep with the lid closed"
  homepage "https://ultimatevegance.github.io/lidon/"

  depends_on macos: :sonoma

  app "LidOn.app"

  zap trash: "~/Library/Preferences/com.lidon.macos.plist"
end
