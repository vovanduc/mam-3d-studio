# Nghiên cứu Forma (wrong-nebula/forma) cho MẮM 3D Studio

> Ngày kiểm tra: **2026-12-05**. Trạng thái: **ADOPT AS OPTIONAL CAD + DFM TOOL (PILOT)**. Căn cứ: đọc trực tiếp README, `Cargo.toml`, `ROADMAP.md`, `LICENSE`, `crates/forma-print/src/main.rs`, `contribute/forma-print.md`, `contribute/retopo.md`, tài liệu units/mesh-processing và APIs của repository. **Chưa build/chạy Forma trên mô hình Mắm, chưa xác nhận kết quả in**.

## 1. Định danh

- Repo: https://github.com/wrong-nebula/forma
- Tài liệu: https://github.com/wrong-nebula/forma/blob/main/README.md
- Version workspace tại lần đọc: `0.4.5`; crate `forma-print` khai báo `0.4.2`.
- Ngôn ngữ: Rust, cung cấp CLI, WASM/npm (`forma-3d`), MCP, optional HTTP server.
- License: **GPL-3.0-or-later** từ `Cargo.toml` và `LICENSE`.
- Lưu ý: README tự báo benchmark nhanh hơn Blender và pass rate rất cao; đây là benchmark của tác giả về các chi tiết cơ khí *không phải* đánh giá độc lập về khả năng điêu khắc chó Border Collie.

## 2. Forma LÀ gì?

Forma là **headless polyhedral/parametric modeling kernel cho AI agents**, không phải image-to-3D generative model. Script dạng `Forma-Pipe` kết hợp primitives (box/cylinder/sphere/torus/sweep/text3d), boolean (add/cut/intersect), bevel, shell, subdivision, mesh queries, deterministic invariant checks, xuất GLB/STL/3MF/OBJ/STEP/SVG/PNG và bridge sang BLEND (cần Blender). MCP mặc định gồm 4 tools: `eval`, `inspect`, `tx`, `export` (API kiểm chứng tại `docs/reference/apis.md`). WASM qua `npm install forma-3d` hoặc `npx forma-3d`.

Một số capability hiện có:
- `load("...glb|obj|stl")`, `remesh(voxel_size=...)`, `decimate(ratio=...)`, `smooth(...)`, `bisect(...)`, `unwrap(...)`.
- Kiểm tra watertight, non-manifold, diện tích, thể tích và kích thước; rollback transaction khi lỗi strict.
- `units("mm")`; 3MF chứa đơn vị, GLB đổi sang metres/Y-up, STL/OBJ không có unit metadata.
- `forma-print` opt-in (không nằm trong default-members): công cụ `check`, `orient`, `export`, `profiles`; code có các mô đun DFM, heatmap, printer profiles, AMS/3MF export.

**Giới hạn**: Đây không phải Blender sculpting, không có mô hình phát sinh từ ảnh thật, không cung cấp Fur Groom/PBR painting như trình chỉnh sửa nghệ thuật; character rigging/animation là companion app ngoài phạm vi core. `forma-retopo` hỗ trợ field-aligned edge-flow vẫn là feasibility/deferred, không được nhầm với `remesh`/QEM đơn giản đang có.

## 3. Áp dụng vào pipeline MẮM

| Giai đoạn | Giá trị thực tế của Forma | Ưu tiên | Gate |
|---|---|---|---|
| Ảnh thật -> Master sculpt | Không thay AI Image-to-3D hoặc người điêu khắc | Không dùng làm generator | Mắm đúng ngoại hình |
| V0.1 AI mesh lỗi nhiều chó | Không thể sửa semantics đa đối tượng bằng 1 lệnh remesh | Không cố cứu V0.1 | Chuyển sang ảnh 1 con chó |
| V0.2 mesh một Mắm đã có | Import, thống kê, remesh/decimate có kiểm soát | Pilot sau khi có mesh | So sánh trước/sau ngoại hình, lông |
| Phụ kiện (vòng móc/đế/biển MẮM) | Booleans, torus, tube, text3d, mm, kích thước, xuất STL/3MF | **Ưu tiên cao** | Vòng gắn vào khối chính, kiểm tra tải |
| Multi-color | Chỉ hữu ích khi thiết kế **tách hình học thành các part/material**; UV/texture bitmap KHÔNG tự biến thành 4 vật liệu AMS | Ưu tiên cao | Kiểm tra mapping trong Bambu Studio |
| Print DFM | `forma-print check`, orientation, wall thickness, overhang, islands, contact, heatmap | **Ưu tiên cao** | Không thay slicer, vẫn in thử |
| Website review | Export phiên bản GLB đã chuẩn hoá, có thể làm backend/CI CLI riêng | Trung bình | Web GLB phải giữ đúng geometry |
| 5 poses | Parametric accessory reuse; KHÔNG có rigging/pose skeleton tự động | Trung bình | Blender/rigging riêng |

### Quy trình kiến trúc

```text
7 ảnh gốc MẮM (private)
  -> single-subject input (không collage)
  -> [TripoSR / SF3D / Hunyuan3D local / Blender thủ công]
  -> Master sculpt high-detail trong Blender  <-- source of truth
  -> [Forma core tùy chọn]
       + import và kiểm tra hình học
       + vòng móc / đế / chữ 3D có tham số chính xác
       + cắt / remesh / decimate trên bản làm việc
  -> [Forma-print tùy chọn] DFM + hướng in + 3MF đề xuất
  -> Blender mesh/material QA và xuất các part thực tế
  -> Bambu Studio (AMS profile, support, toolpath, vật liệu)
  -> print test 50mm & 80mm, thử sức bền lỗ móc
  -> GLB đã duyệt cho Mắm 3D Studio
```

**Giữ master Blender high-detail riêng**: remesh và decimation có thể mất lông nổi, UV, texture và đường phân màu. Không dùng Forma thay thế artist approval.

## 4. Chính xác: `forma-print` có gì?

Đã kiểm tra `crates/forma-print/src/main.rs` tồn tại, có các lệnh:
- `forma-print check <input|-> [--printer <id>] [--material <id>] [--unit m|mm|auto] [--scale <n>] [--heatmap <path.png>] [--layer-height <n>] [--nozzle <n>] [--json]`
- `forma-print orient <input|-> ... [--out <path>] [--json]`
- `forma-print export <input|-> --out <path.(3mf|step|stl|obj|glb)> ... [--orient] [--json]`
- `forma-print profiles [--tech fdm|sla|msla|sls] [--json]`

`contribute/forma-print.md` liệt kê profiles `bambu_a1_mini`, `bambu_a1`, `bambu_p1s`, `bambu_x1c`, `bambu_h2d_single`, `bambu_h2d_dual`. Tier 1 được tác giả ghi đã phát hành trong ROADMAP. Những số liệu vật liệu/AMS trong tài liệu là **screening heuristics**, không phải cấu hình máy thật được xác thực và không bảo đảm tương thích với mọi firmware Bambu Studio. Không tự động deploy hay gửi lệnh tới máy in.

### Ví dụ CLI trong pipeline (CHƯA chạy/verify)

```bash
# Khuyến nghị dùng version đã pin, kiểm tra release và sandbox trước khi dùng trên file gốc.
cargo build --release -p forma-print

./target/release/forma-print profiles --tech fdm --json
./target/release/forma-print check   exports/mam-01-preview.stl   --printer bambu_a1 --unit mm --nozzle 0.4   --heatmap reports/mam-01-dfm.png --json   > reports/mam-01-dfm.json
```

Ở ví dụ này phải có trước `exports/mam-01-preview.stl` đã được lấy từ mô hình một Mắm. Các cờ và lệnh `check` có trong CLI. **Chưa xây/build, chưa xác minh binary và output.** Kết quả DFM không thay một test slice/physical test.

## 5. Units / toạ độ — rủi ro gây lỗi kích thước

- Forma default unit là **metre**; script cho keychain nên khai báo **`units("mm")`**.
- `.3mf`: tự ghi `unit="millimeter"` khi khai báo mm.
- `.glb`: chuyển vị trí vertex sang metre và trục Y-up theo glTF.
- `.stl`/`.obj`: raw values, không lưu unit; khi sang Bambu Studio phải xác nhận mm.
- Khi import GLB của mô hình AI chưa rõ đơn vị, không được phán đoán và xuất 50mm mà thiếu kiểm tra bounding box và các hướng.

## 6. Phân tích GPL cho tương lai thương mại

License hiện tại là **GPL-3.0-or-later** (không phải MIT hoặc Apache). Dùng công cụ nguyên bản để tự tạo mô hình 3D là việc khác với đóng gói/phân phối code Forma hoặc nhúng `forma-3d` WASM vào web app. Nếu phân phối mã nguồn hoặc binary có kết hợp GPL, có thể phát sinh nghĩa vụ copyleft. Đánh giá tư vấn pháp lý khi làm SaaS/website thương mại, đặc biệt nếu tích hợp trực tiếp library WASM; trước mắt dùng CLI tách biệt trong build pipeline với tuân thủ license.

Không mặc định rằng file STL/3MF do công cụ xuất ra bị GPL chỉ vì được tạo bằng Forma; xét quyền các nguồn đầu vào và nội dung tác phẩm.

## 7. So sánh đúng vai trò

| Engine | Vai trò | Chạy dùng ngay? |
|---|---|---|
| TripoSR / Stable Fast 3D | Ảnh -> initial 3D | Cần local GPU / compute phù hợp |
| Blender | Sculpt + chỉnh đặc điểm riêng Mắm + phân màu | Có, cần người/công cụ thực thi |
| Kiln (Qiao 2026) | Research on mesh retopo/edit | Chưa có triển khai public được xác nhận trong khảo sát trước |
| **Forma** | Programmatic CAD, QA, printability/3MF automation | Repo code, npm và crate sẵn có; chưa chạy thử trên Mắm |
| Bambu Studio | Slice/AMS/support/time/purge | Bắt buộc thử |

## 8. Pilot nhỏ cần làm trước khi tích hợp sâu

1. Chốt một bản snapshot/version của Forma. Kiểm tra license, dependencies và tải từ repo chính chủ.
2. Test **independent CAD fixture**: vòng móc `torus` có kích thước mm, export 3MF + preview; vật lý mẫu chưa làm.
3. Test `forma-print profiles` và `check` trên file STL fixture có kích thước rõ; xem cảnh báo có hợp lý.
4. Khi V0.2 có một Mắm duy nhất, chạy import/export **trên bản sao**, đo hình học và kiểm tra liệu UV, mảng lông, chi tiết mặt và vật liệu được giữ.
5. Cross-check mọi 3MF qua Bambu Studio. Đối chiếu cấu trúc AMS và đo thực tế trên bản in.
6. Chỉ chấp nhận vào production pipeline nếu pass 3D viewer, mesh QA, slicer QA, physical tests.

## 9. Đánh giá quyết định

**Tích hợp Forma như optional CAD/DFM accelerator, ưu tiên vòng móc và DFM.** Không đưa vào critical path MAM-01 master sculpt. Không tuyên bố nó tạo được lông realistic, khôi phục V0.1 collage hoặc in màu tự động từ image texture. License GPL là gate trước khi dùng trong website thương mại.

## Nguồn trực tiếp (kiểm tra ngày 2026-12-05)

- https://github.com/wrong-nebula/forma/blob/main/README.md
- https://github.com/wrong-nebula/forma/blob/main/Cargo.toml
- https://github.com/wrong-nebula/forma/blob/main/LICENSE
- https://github.com/wrong-nebula/forma/blob/main/ROADMAP.md
- https://github.com/wrong-nebula/forma/blob/main/docs/how-to/units-and-mesh-processing.md
- https://github.com/wrong-nebula/forma/blob/main/docs/reference/language-and-formats.md
- https://github.com/wrong-nebula/forma/blob/main/docs/reference/apis.md
- https://github.com/wrong-nebula/forma/blob/main/crates/forma-print/src/main.rs
- https://github.com/wrong-nebula/forma/blob/main/contribute/forma-print.md
- https://github.com/wrong-nebula/forma/blob/main/contribute/retopo.md

Các benchmark do dự án tự công bố, không được coi là xác nhận độc lập. Đây là đánh giá khả thi dựa trên source code và docs, **chưa chạy mô hình hoặc xuất file nào bằng Forma trong dự án Mắm**.
