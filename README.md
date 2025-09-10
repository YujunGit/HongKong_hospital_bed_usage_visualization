# 医院病床使用可视化大屏（Flask + ECharts）

一个基于 Flask（后端）+ ECharts（前端）的轻量可视化大屏，用于展示医院/科室的病床占用与分布情况。

## 功能概览（≤4 图）
- 总览 KPI：总床位、已占用、空闲床位、总体占用率（环形进度）
- 各医院占用率（降序、横向柱、≥90% 高亮）
- 科室占用率（折线，含 90% 警戒线）
- 医院空闲病床数（降序、横向柱）

## 目录结构
- `app.py`：Flask 应用与 API 路由
- `data_loader.py`：读取并聚合 `hospital_bed_usage_data.xlsx`
- `templates/index.html`：大屏页面与 ECharts 配置
- `requirements.txt`：依赖列表
- `hospital_bed_usage_data.xlsx`：示例数据

## 环境准备
```bash
# 1) 创建并激活虚拟环境
python3 -m venv .venv
source .venv/bin/activate

# 2) 安装依赖
pip install -r requirements.txt
```

## 启动
```bash
# 默认端口 5000，若被占用可改 5050
FLASK_APP=app.py flask run --host=0.0.0.0 --port=5050
```
访问 `http://127.0.0.1:5050`。

如需释放 5000 端口：
```bash
lsof -nP -iTCP:5000 -sTCP:LISTEN
kill <PID>
```

## 数据说明
- Excel 字段（示例）：`hospital_id, hospital_name, department_id, department_name, ward_id, total_beds, occupied_beds, available_beds, occupancy_rate, ...`
- 后端会按医院/科室聚合并计算占用率（`occupied_beds / total_beds * 100`）。

## 常见自定义
- 修改阈值/警戒线：在 `templates/index.html` 中 `markLine` 的 `yAxis` 值
- 调整排序：在 `app.py` 的各 `/api/...` 聚合结果后排序逻辑
- UI 风格：编辑 `templates/index.html` 中的 CSS 与 ECharts 主题颜色

## 开发建议
- 仅用于演示/开发环境。生产请使用专业 WSGI（如 gunicorn/uwsgi）与前端构建/部署方案。

## 许可证
本示例仅用于学习与交流。
