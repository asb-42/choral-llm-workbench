import { Module } from "@nestjs/common";
import { ScoreController } from "./score.controller";

@Module({
  controllers: [ScoreController],
  providers: [],
})
export class ScoreModule {}
