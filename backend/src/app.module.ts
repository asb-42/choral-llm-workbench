import { Module } from "@nestjs/common";
import { HarmonizeModule } from "./llm/harmonize.module";
import { LlmModule } from "./llm/llm.module";
import { ScoreModule } from "./score/score.module";

@Module({
  imports: [HarmonizeModule, LlmModule, ScoreModule],
  controllers: [],
  providers: [],
})
export class AppModule {}
