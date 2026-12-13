# Tạo bản phát hành / Build a release

## Tiếng Việt

Chạy các lệnh từ kho dữ liệu, không chạy trong kho ứng dụng. Dùng Python 3.12 trở lên và các thư mục nguồn media chỉ đọc. Git lưu các bản gốc `raw/`, công cụ `tools/`, tài liệu và hai tệp kiểm kê cho từng phiên bản trong `releases/`. Không đưa tệp ZIP, SQLite, thư mục giải nén, mật khẩu hoặc tệp ngoài danh sách vào Git.

1. Đối chiếu các thay đổi trong `raw/` và cập nhật `sources.tsv` bằng `python tools/records.py --refresh-lock` sau khi duyệt. Kiểm tra `git diff`. Không chạy lệnh cập nhật danh sách để bỏ qua một lỗi checksum chưa rõ nguyên nhân.
2. Cập nhật số liệu, phiên bản, [CHANGELOG.md](CHANGELOG.md) và ghi chú nguồn trong [CREDIT.md](CREDIT.md). Kiểm tra các ngoại lệ giọng Piper trong `tools/records.py` với hồ sơ nguồn của đợt mới. Khi thay đổi chữ hoặc ID, so lại cách ứng dụng liên kết ảnh và âm, đồng thời kiểm tra thủ công nội dung đã đổi. Bộ dựng chỉ kiểm tra định dạng và liên kết tệp, không thẩm định chất lượng ngôn ngữ.
3. Chạy bộ lệnh bên dưới. Với bản tiếp theo, đổi cả ba chỗ có tên phiên bản và thêm `--previous <phien-ban-truoc>` sau tên phiên bản ở lệnh `tools/release.py`. Nếu đã có thư mục đích trong `dist/`, chọn phiên bản mới hoặc dùng bản sao Git sạch để tái tạo. Công cụ không ghi đè bản đã có.
4. Kiểm tra `git status`, duyệt từng tệp sẽ commit và đưa thay đổi đã duyệt lên nhánh `main`. Dùng một phiên bản mới cho mỗi lần sửa dữ liệu hoặc nội dung ZIP; không thay đổi tệp của phiên bản cũ.

## English

Run from the data repository, never the application repository. Use Python 3.12 or later and read-only media inputs. Git holds `raw/` originals, `tools/`, documentation and two inventory files per version under `releases/`. Do not commit archives, databases, extracted folders, passwords or unlisted files.

1. Review `raw/` edits. Run `python tools/records.py --refresh-lock` only after approving the changes. Review `git diff`. Do not update the lock to silence an unexplained hash mismatch.
2. Update counts, versions, [CHANGELOG.md](CHANGELOG.md) and source notes in [CREDIT.md](CREDIT.md). Check `PIPER_EXCEPTIONS` in `tools/records.py` against the new voice inventory. If Chinese text or IDs change, verify image/audio links and review changed content manually. The packager validates structure and links, not linguistic quality.
3. Run the commands below. For subsequent releases, replace the version string in each command and append `--previous <prior-version>` to `tools/release.py`. Use a fresh checkout for a clean rebuild. Output directories in `dist/` must not already exist.
4. Review `git status` and staged files, then commit approved changes to `main`. Use a new version for any changes to data or ZIP contents; never mutate an existing release.

```sh
python tools/records.py
python tools/media.py v2026.12.13 --webp ../assets.matrixhanzi.online/webp --audio ../audio-factory/production-audio-v1/audio/v1
python tools/release.py v2026.12.13
python tools/use.py dist/v2026.12.13
```

Nếu chỉ còn bản tải từ Releases, giải nén tất cả ZIP đã kiểm sang cùng một thư mục và thay hai đường dẫn bằng `--webp <root>/webp --audio <root>/audio/v1`. Dùng đúng commit chứa phiên bản gốc và cùng thư viện nén để tái tạo từng byte (bản `v2026.12.13` dùng CPython 3.12.10). Nếu kết quả khác `releases/<version>/SHA256SUMS`, hãy dừng và tìm nguyên nhân.

To rebuild from downloaded release files, verify and extract all ZIPs into one folder and pass `--webp <root>/webp --audio <root>/audio/v1`. Use the original Git revision and compression library for a byte-level rebuild (`v2026.12.13` used CPython 3.12.10). Investigate any mismatch against `releases/<version>/SHA256SUMS` before proceeding.

## Phát hành trên GitHub / GitHub release workflow

Chỉ thực hiện bằng tài khoản GitHub của dự án đã được xác nhận. Ví dụ PowerShell bên dưới giả định bạn đã đăng nhập GitHub CLI (`gh`) và kho đã đẩy lên `main`. Khi tải nhiều tệp ZIP lớn, nên tạo Release ở trạng thái `--draft`, kiểm tra đủ tệp và giá trị SHA-256 trên GitHub xong mới chuyển sang công khai (`--draft=false`).

Only run the example below from the verified project GitHub account. It assumes an existing `gh` login and a clean `main` branch. For multi-asset uploads, create the release with `--draft`, verify all uploaded assets and SHA-256 digests, and then publish it with `--draft=false`.

```powershell
$ErrorActionPreference = 'Stop'
$owner = 'devnghiepdu12224'
$repo = "$owner/matrixhanzi-data"
$tag = 'v2026.12.13'
$dir = "dist/$tag"
function Check-Repo {
    $login = gh api --hostname github.com user --jq '.login'
    if ($LASTEXITCODE -ne 0 -or $login -ne $owner) { throw 'Verify account' }
    $r = gh api --hostname github.com "repos/$repo" | ConvertFrom-Json
    if ($LASTEXITCODE -ne 0 -or $r.full_name -ne $repo -or $r.permissions.admin -ne $true) { throw 'Check repo permissions' }
}
if ((Split-Path -Leaf (git rev-parse --show-toplevel)) -ne 'matrixhanzi-data' -or
    (git branch --show-current) -ne 'main' -or (git status --porcelain)) { throw 'Check data repository' }
$sha = git rev-parse HEAD
if ($LASTEXITCODE -ne 0) { throw 'Commit required' }
python tools/use.py $dir
if ($LASTEXITCODE -ne 0) { throw 'Verification failed' }
$meta = Get-Content -Raw -LiteralPath "releases/$tag/manifest.json" | ConvertFrom-Json
$files = @('manifest.json','SHA256SUMS','text.zip') + @($meta.media_archives.PSObject.Properties.Name)
Check-Repo
git push "https://github.com/$repo.git" HEAD:refs/heads/main
if ($LASTEXITCODE -ne 0) { throw 'Push failed' }
gh release create $tag --repo "github.com/$repo" --draft --target $sha --title $tag --notes "MatrixHanzi Data $tag. See LICENSE.md and CREDIT.md."
if ($LASTEXITCODE -ne 0) { throw 'Do not replace an existing release' }
foreach ($name in $files) {
    gh release upload $tag "$dir/$name" --repo "github.com/$repo"
    if ($LASTEXITCODE -ne 0) { throw "Upload failed: $name" }
}
$release = gh release view $tag --repo "github.com/$repo" --json assets,isDraft | ConvertFrom-Json
if ($LASTEXITCODE -ne 0 -or $release.assets.Count -ne $files.Count) { throw 'Check remote assets' }
foreach ($name in $files) {
    $asset = @($release.assets | Where-Object { $_.name -eq $name })
    $hash = (Get-FileHash -Algorithm SHA256 "$dir/$name").Hash
    if ($asset.Count -ne 1 -or $asset[0].digest -ne "sha256:$hash") { throw "Check remote digest: $name" }
}
gh release edit $tag --repo "github.com/$repo" --draft=false
if ($LASTEXITCODE -ne 0) { throw 'Publish failed' }
```

Nếu phiên bản CLI không trả `digest`, tải lại từng tệp vào thư mục trống để so SHA-256 trước khi chạy `gh release edit ... --draft=false`. Không tải đè lên bản phát hành đã công bố; khi có sửa đổi hãy phát hành phiên bản mới.

If your CLI version does not report `digest`, download the assets to a fresh folder and verify SHA-256 checksums before running `gh release edit ... --draft=false`. Never overwrite a published release; issue a new version for any fix.
