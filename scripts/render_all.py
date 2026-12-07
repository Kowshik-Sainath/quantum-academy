"""Render course Manim animations (Module 1 & Module 2) to compressed MP4 + poster PNG assets."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANIM_OUT = ROOT / "docs" / "assets" / "animations"
MEDIA_TMP = ROOT / "media"

SCENES: list[tuple[str, str, str]] = [
    ("animations/lesson_1_1_complex.py", "ComplexPlane", "1_1_complex_plane"),
    ("animations/lesson_1_1_complex.py", "ComplexAddMultiply", "1_1_complex_add_multiply"),
    ("animations/lesson_1_1_complex.py", "ConjugateAndModulus", "1_1_conjugate_and_modulus"),
    ("animations/lesson_1_1_complex.py", "EulerFormula", "1_1_euler_formula"),
    ("animations/lesson_1_1_complex.py", "PhaseVsMagnitude", "1_1_phase_vs_magnitude"),
    ("animations/lesson_1_2_linear_algebra.py", "VectorsAsStates", "1_2_vectors_as_states"),
    ("animations/lesson_1_2_linear_algebra.py", "InnerProductOverlap", "1_2_inner_product_overlap"),
    ("animations/lesson_1_2_linear_algebra.py", "MatrixAsTransformation", "1_2_matrix_as_transformation"),
    ("animations/lesson_1_2_linear_algebra.py", "UnitaryPreservesLength", "1_2_unitary_preserves_length"),
    ("animations/lesson_1_2_linear_algebra.py", "EigenvectorsSurviveTransform", "1_2_eigenvectors_survive"),
    ("animations/lesson_1_2_linear_algebra.py", "TensorProductBuild", "1_2_tensor_product_build"),
    ("animations/lesson_1_2_linear_algebra.py", "EntangledNotAProduct", "1_2_entangled_not_product"),
    ("animations/lesson_1_3_probability.py", "BornRuleBars", "1_3_born_rule_bars"),
    ("animations/lesson_1_3_probability.py", "ManyShotsConverge", "1_3_many_shots_converge"),
    ("animations/lesson_1_4_supporting.py", "ReversibleVsIrreversible", "1_4_reversible_vs_irreversible"),
    ("animations/lesson_1_4_supporting.py", "GradientDescentLandscape", "1_4_gradient_descent"),
    # Module 2: Introduction to Quantum Mechanics
    ("animations/lesson_2_1.py", "ProbabilityVsAmplitude", "2_1_probability_vs_amplitude"),
    ("animations/lesson_2_1.py", "CoinInterference", "2_1_coin_interference"),
    ("animations/lesson_2_1.py", "PhaseCancelsPaths", "2_1_phase_cancels_paths"),
    ("animations/lesson_2_2.py", "ClassicalPellets", "2_2_classical_pellets"),
    ("animations/lesson_2_2.py", "WaveInterference", "2_2_wave_interference"),
    ("animations/lesson_2_2.py", "SingleParticleBuildup", "2_2_single_particle_buildup"),
    ("animations/lesson_2_2.py", "WhichPathErasure", "2_2_which_path_erasure"),
    ("animations/lesson_2_3.py", "MalusProjection", "2_3_malus_projection"),
    ("animations/lesson_2_3.py", "ThreePolarizers", "2_3_three_polarizers"),
    ("animations/lesson_2_3.py", "MachZehnderOpen", "2_3_mach_zehnder_open"),
    ("animations/lesson_2_3.py", "MachZehnderBlocked", "2_3_mach_zehnder_blocked"),
    ("animations/lesson_2_4.py", "SternGerlachDiscrete", "2_4_stern_gerlach_discrete"),
    ("animations/lesson_2_4.py", "SequentialSGErasesZ", "2_4_sequential_sg_erases_z"),
    ("animations/lesson_2_4.py", "EigenstatesAndProjectors", "2_4_eigenstates_and_projectors"),
    ("animations/lesson_2_5.py", "FourierUncertainty", "2_5_fourier_uncertainty"),
    ("animations/lesson_2_5.py", "WavepacketVsEigenstate", "2_5_gaussian_wavepacket_vs_eigenstate"),
    ("animations/lesson_2_5.py", "QuantumTunnelling", "2_5_quantum_tunnelling"),
    ("animations/lesson_2_5.py", "HardwareTunnellingAndSuperposition", "2_5_hardware_and_superposition_preview"),
]


def find_ffmpeg() -> str:
    found = shutil.which("ffmpeg")
    if found:
        return found
    winget_root = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Packages"
    if winget_root.exists():
        matches = list(winget_root.rglob("ffmpeg.exe"))
        if matches:
            return str(matches[0])
    raise FileNotFoundError("ffmpeg not found on PATH or in WinGet packages.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Module 1 Manim animations.")
    parser.add_argument("--preview", action="store_true", help="Render fast 480p15 previews instead of 720p30 final.")
    parser.add_argument("--only", help="Optional scene slug or class substring filter.")
    args = parser.parse_args()

    ANIM_OUT.mkdir(parents=True, exist_ok=True)
    ffmpeg_exe = find_ffmpeg()
    ffmpeg_dir = str(Path(ffmpeg_exe).parent)

    env = os.environ.copy()
    env["PATH"] = ffmpeg_dir + os.pathsep + env.get("PATH", "")
    env["PYTHONPATH"] = str(ROOT) + os.pathsep + str(ROOT / "src") + os.pathsep + env.get("PYTHONPATH", "")

    manim_exe = Path(sys.executable).parent / ("manim.exe" if os.name == "nt" else "manim")
    quality_flags = ["-ql"] if args.preview else ["-qm", "--fps", "30"]
    quality_dir = "480p15" if args.preview else "720p30"

    total_bytes = 0
    for rel_file, scene_cls, slug in SCENES:
        if (
            args.only
            and args.only.lower() not in slug.lower()
            and args.only.lower() not in scene_cls.lower()
            and args.only.lower() not in rel_file.lower()
        ):
            continue

        print(f"\n=== Rendering {scene_cls} -> {slug}.mp4 ===")
        cmd = [str(manim_exe), *quality_flags, "--media_dir", str(MEDIA_TMP), str(ROOT / rel_file), scene_cls]
        subprocess.run(cmd, env=env, check=True)

        stem = Path(rel_file).stem
        raw_mp4 = MEDIA_TMP / "videos" / stem / quality_dir / f"{scene_cls}.mp4"
        if not raw_mp4.exists():
            raise FileNotFoundError(f"Expected rendered video at {raw_mp4}")

        final_mp4 = ANIM_OUT / f"{slug}.mp4"
        final_png = ANIM_OUT / f"{slug}.png"

        # Re-encode compactly for web playback (H.264, CRF 24, yuv420p, faststart)
        subprocess.run(
            [
                ffmpeg_exe, "-y", "-i", str(raw_mp4),
                "-c:v", "libx264", "-preset", "medium", "-crf", "24",
                "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                "-an", str(final_mp4),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        # Extract a clean representative poster frame near the end (1.2s before EOF)
        subprocess.run(
            [
                ffmpeg_exe, "-y", "-sseof", "-1.2", "-i", str(final_mp4),
                "-frames:v", "1", "-update", "1", str(final_png),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        mp4_kb = final_mp4.stat().st_size / 1024
        png_kb = final_png.stat().st_size / 1024
        total_bytes += final_mp4.stat().st_size + final_png.stat().st_size
        print(f"  Saved {final_mp4.name} ({mp4_kb:.1f} KB) + {final_png.name} ({png_kb:.1f} KB)")

    print(f"\nAll selected animations rendered! Total size: {total_bytes / (1024 * 1024):.2f} MB")


if __name__ == "__main__":
    main()
