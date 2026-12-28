cask "lidon" do
  version "1.0.2,102"
  sha256 "e673b8092e09091ad8d2ad7c31ba96e5be5621b3607fbabef4ceeb6ba9809848"

  url "https://github.com/ultimatevegance/lidon/releases/download/v#{version.csv.first}/LidOn-#{version.csv.first}-#{version.csv.second}-universal.zip"
  name "LidOn"
  desc "Menu bar utility to prevent sleep with the lid closed"
  homepage "https://ultimatevegance.github.io/lidon/"

  depends_on macos: :sonoma

  app "LidOn.app"

  zap trash: "~/Library/Preferences/com.lidon.macos.plist"
end
