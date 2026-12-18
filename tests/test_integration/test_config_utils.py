from __future__ import annotations

import spikewrap as sw


def test_load_config_dict_accepts_str_path(tmp_path):
    """Verify string paths work in load_config_dict and Session config inference."""
    config_dict = {
        "preprocessing": {"1": ["bandpass_filter", {"freq_min": 300}]},
        "sorting": {"kilosort4": {}},
    }
    config_path = tmp_path / "custom_config.yaml"
    sw.save_config_dict(config_dict, config_path.name, folder=tmp_path)

    loaded_from_path = sw.load_config_dict(config_path)
    loaded_from_str = sw.load_config_dict(str(config_path))
    assert loaded_from_str == loaded_from_path == config_dict

    pp_steps = sw.Session._infer_steps_from_configs_argument(
        str(config_path), "preprocessing"
    )
    sorting_steps = sw.Session._infer_steps_from_configs_argument(
        str(config_path), "sorting"
    )
    assert pp_steps == config_dict["preprocessing"]
    assert sorting_steps == config_dict["sorting"]
