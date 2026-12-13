# Tạo bản lưu riêng / Build a private release

## Tiếng Việt

Chạy từ kho dữ liệu, không chạy trong kho ứng dụng. Dùng Python 3.12 trở lên và các thư mục nguồn chỉ đọc. Git lưu các bản gốc, công cụ, tài liệu và hai tệp kiểm kê của từng phiên bản. Không đưa ZIP, SQLite, thư mục giải nén, mật khẩu, hồ sơ quyền hoặc tệp ngoài danh sách vào Git.

1. Đối chiếu các thay đổi trong `raw/` và cập nhật `sources.tsv` bằng `python tools/records.py --refresh-lock` sau khi duyệt. Kiểm tra `git diff`. Không chạy lệnh cập nhật danh sách để bỏ qua một lỗi checksum chưa rõ nguyên nhân.
2. Cập nhật số liệu, phiên bản và hồ sơ quyền trong tài liệu. Kiểm tra các ngoại lệ giọng Piper trong `tools/records.py` với hồ sơ nguồn của đợt mới. Khi thay đổi chữ hoặc ID, so lại cách ứng dụng dữ liệu gốc liên kết ảnh và âm. Kiểm tra thủ công nội dung đã đổi. Bộ dựng kiểm tra tệp, không thẩm định chất lượng ngôn ngữ.
3. Dùng lệnh bên dưới. Với bản tiếp theo, đổi cả ba chỗ có tên phiên bản và thêm `--previous v2026.12.13` sau phiên bản ở lệnh `tools/release.py`. Nếu đã có thư mục đích, chọn phiên bản mới hoặc dùng bản sao Git sạch để tái tạo. Công cụ không ghi đè bản đã có.
4. Kiểm tra `git status`, duyệt từng tệp sẽ commit và chỉ đưa thay đổi đã duyệt vào nhánh `main`. Dùng một phiên bản mới cho mỗi lần sửa dữ liệu hoặc ZIP. Không thay nội dung bản cũ.

## English

Run from the data repository, never the application repository. Use Python 3.12 or later and read-only media inputs. Git holds originals, tools, documentation and two inventory files per version. Do not commit archives, databases, extracted folders, passwords, rights evidence or unlisted files.

1. Review `raw/` edits. Run `python tools/records.py --refresh-lock` only after approving the changes. Review `git diff`. Do not update the lock to silence an unexplained hash mismatch.
2. Update counts, versions and rights notes. Check the Piper exception symbols in `tools/records.py` against the new voice inventory. If Chinese text or IDs change, compare links with the source application and review the changed content by hand.
3. Run the commands below. For updates, replace the version in each command and append `--previous v2026.12.13` to the `tools/release.py` command. Use a fresh checkout for an exact rebuild. Output directories must not already exist.
4. Review `git status` and each staged file. Commit only approved changes to `main`. Use a new version for any changes to data or ZIP contents.

```sh
python tools/records.py
python tools/media.py v2026.12.13 --webp ../assets.matrixhanzi.online/webp --audio ../audio-factory/production-audio-v1/audio/v1
python tools/release.py v2026.12.13
python tools/use.py dist/v2026.12.13
```

Nếu chỉ còn bản tải, giải nén tất cả ZIP đã kiểm sang cùng một thư mục và thay hai đường dẫn bằng `--webp <root>/webp --audio <root>/audio/v1`. Dùng đúng commit chứa phiên bản gốc và cùng thư viện nén để tái tạo từng byte. Bản đầu dùng CPython 3.12.10. Nếu kết quả khác `releases/<version>/SHA256SUMS`, hãy dừng và tìm nguyên nhân.

To rebuild from downloaded files, verify and extract all ZIPs into one folder. Pass `--webp <root>/webp --audio <root>/audio/v1`. Use the original Git revision and compression library for a byte-level rebuild. The first release used CPython 3.12.10. Investigate any difference from `releases/<version>/SHA256SUMS` before proceeding.

## GitHub riêng tư / Private GitHub only

Chỉ thực hiện bằng tài khoản GitHub của dự án đã được xác nhận. Đây là ví dụ PowerShell cho GitHub CLI đã đăng nhập. Không tự đổi tài khoản hay thêm quyền. Chỉ khi tạo kho mới và đã xác nhận tên chưa dùng, chạy `gh repo create OWNER/matrixhanzi-data --private` một lần. Nếu kho đã có, bỏ qua lệnh tạo. Không đổi quyền hiển thị của một kho hiện có. Kiểm tra đúng tài khoản sở hữu, trạng thái PRIVATE, không có cộng tác viên và chưa có bản cùng tên. Không tạo bản công khai.

Only run the example below from the verified project GitHub account. It assumes an existing GitHub CLI login. Do not switch accounts or grant permissions. For a new, unused name only, run `gh repo create OWNER/matrixhanzi-data --private` once. Skip creation for an existing repository. Do not change its visibility. Check the repository owner, PRIVATE visibility, no collaborators and an unused release name. Keep the release in draft.

```powershell
$ErrorActionPreference = 'Stop'
$owner = 'REPLACE_WITH_VERIFIED_LOGIN'
$repo = "$owner/matrixhanzi-data"
$tag = 'v2026.12.13'
$dir = "dist/$tag"
function Check-Private {
    $login = gh api --hostname github.com user --jq '.login'
    if ($LASTEXITCODE -ne 0 -or $login -ne $owner) { throw 'Verify account' }
    $r = gh api --hostname github.com "repos/$repo" | ConvertFrom-Json
    if ($LASTEXITCODE -ne 0 -or $r.full_name -ne $repo -or $r.visibility -ne 'private' -or
        $r.private -ne $true -or $r.permissions.admin -ne $true) { throw 'Not private or not owner' }
    $users = @(gh api --hostname github.com "repos/$repo/collaborators" --paginate --jq '.[].login')
    if ($LASTEXITCODE -ne 0 -or @($users | Where-Object { $_ -ne $owner }).Count) { throw 'Check access' }
}
if ((Split-Path -Leaf (git rev-parse --show-toplevel)) -ne 'matrixhanzi-data' -or
    (git branch --show-current) -ne 'main' -or (git status --porcelain)) { throw 'Check data repository' }
$sha = git rev-parse HEAD
if ($LASTEXITCODE -ne 0) { throw 'Commit required' }
python tools/use.py $dir
if ($LASTEXITCODE -ne 0) { throw 'Verification failed' }
$meta = Get-Content -Raw -LiteralPath "releases/$tag/manifest.json" | ConvertFrom-Json
$files = @('manifest.json','SHA256SUMS','text.zip') + @($meta.media_archives.PSObject.Properties.Name)
Check-Private
git push "https://github.com/$repo.git" HEAD:refs/heads/main
if ($LASTEXITCODE -ne 0) { throw 'Push failed' }
Check-Private
gh release create $tag --repo "github.com/$repo" --draft --target $sha --title $tag --notes 'Private data review. See LICENSE.md and CREDIT.md.'
if ($LASTEXITCODE -ne 0) { throw 'Do not replace an existing release' }
foreach ($name in $files) {
    Check-Private
    $draft = gh release view $tag --repo "github.com/$repo" --json isDraft --jq '.isDraft'
    if ($LASTEXITCODE -ne 0 -or $draft -ne 'true') { throw 'Not a draft' }
    gh release upload $tag "$dir/$name" --repo "github.com/$repo"
    if ($LASTEXITCODE -ne 0) { throw "Upload failed: $name" }
}
Check-Private
$release = gh release view $tag --repo "github.com/$repo" --json assets,isDraft | ConvertFrom-Json
if ($LASTEXITCODE -ne 0 -or !$release.isDraft -or $release.assets.Count -ne $files.Count) { throw 'Check remote assets' }
foreach ($name in $files) {
    $asset = @($release.assets | Where-Object { $_.name -eq $name })
    $hash = (Get-FileHash -Algorithm SHA256 "$dir/$name").Hash
    if ($asset.Count -ne 1 -or $asset[0].digest -ne "sha256:$hash") { throw "Check remote digest: $name" }
}
```

Nếu phiên bản CLI không trả `digest`, tải lại từng tệp vào nơi trống để so SHA-256. Không tải lại lên bằng tùy chọn ghi đè. Nếu chưa xác minh xong, giữ nguyên trạng thái nháp.

If the CLI does not report `digest`, download to a fresh directory and compare SHA-256 values. Do not overwrite remote files. Keep the release in draft while verification is incomplete.
